# Sharp number of distinct answers on the exact density envelope

[PROOF, provisional hand proof] The positive excess problem in [joint frame excess](frame-joint-excess.md) and the density-only problem have different list sizes. Here a second sign test must respect the same missing rectangles as the first one. This produces a divisibility condition and, at powers of two, a further loss from three transverse planes.

## 1. Statement

Use [exact signs §1](exact-half-signs.md) at fixed positive sufficiently small $\delta$ with integer $L=(1+\delta)/\delta$. We can and do require $L\ge16$. Use either density $d=1-1/L$ with no count hypothesis or $d=(1-1/L)/2$ with subcubic counts. A test is a sequence of real pair signs as there attaining $p_*(\delta)$ in the limit. An answer is the sign product on a loose triangle. Two answers are separated if their disagreement fraction on loose triangles has positive lower limit.

Let $Q$ be the largest power of two dividing $L$. Over these tables, the sharp maximum number of pairwise separated answers in a fixed list is
$$
          \boxed{
          \begin{cases}
           1 & Q\le2,\\
           Q^2 & 4\le Q<L,\\
           9Q^2/64 & Q=L .
          \end{cases}}                                             \tag{1}
$$
This holds also when only six-vertex sign tests are allowed. The assertions concern equality at fixed positive $\delta$, without a rate as $\delta\to0$.

## 2. A joint additive law for both the actual and missing pairs

Take a common finite list on one sequence. Work on a subsequence realizing the limits of all the finite types in [hole classes §2](hole-classes.md), simultaneously including all readings for all tests. Null types are omitted. Each test gives a forbidden indicator on each pair of type spaces. These indicators agree almost surely across tests. Indeed every one predicts the same physical pair cut limit $\beta$ times its complement, and a disagreement on a positive type rectangle would have nonvanishing cut cost. Write $F_{XY},F_{YZ},F_{ZX}$ for the common forbidden indicators. Their degrees are $v=1/L$.

Concatenate the primary labels into vectors in a product of copies of $V=\mathbb F_2^2$. The limiting actual triple law has these vectors summing to zero. Its pair densities are $(1-F)/(1-v)$, since the finite type masses and the physical shadows give those probabilities on every type pair. We claim there is **also** a triple law, of pair densities $F/v$, on which the vectors sum to zero. Take the first test. Choose uniformly one of its sixteen compatible triples of primary classes and one of the $L$ common reading cells there. Sample a vertex type from each of the three cells independently in its conditional measure. Each pair has the required density. The triple has all three pairs forbidden, so by the third bullet of hole classes §2 **every** test has compatible primary labels. This also shows that the joint label is constant in each one of the three chosen cells, since independent random vectors of fixed sum are deterministic.

Mix the two laws with weights $1-v,v$. Its pairs have product measure, and the joint labels sum to zero. Translate the three labels separately by an occupied label triple to put zero in every support. These translations preserve every answer by the zero-sum property. With the first label fixed, the second and third laws are translates by that label, and cyclically. Taking zero first shows all three laws coincide. The common law is invariant by each support element, hence is uniform on a binary subgroup $H$.

Write $|H|=4m$. Each test is a surjection $\pi:H\to V$ and depends in its answer only on $\ker\pi$. Each joint label class has mass $1/(4m)$. It is a union of whole cells of measure $1/(4L)$ for any one compatible block of the first test containing its primary class. Thus $s=L/m$ is an integer and $m\mid Q$. If $m=2$, split $H=V\oplus\mathbb F_2$ using the first projection. At a fixed compatible primary triple the $L$ cell triples have three last bits, balanced on each side and summing to zero. Each of the four possible patterns then occurs $L/4$ times by the three balance equations. Thus $m=2$ requires $4\mid L$, proving the first case of (1).

## 3. Planes at single letters

At a fixed supported type $x$, the forbidden neighbors on the second part have exactly four joint labels $y_j$, one for each primary class $j$. This follows by the cell constancy in §2. Their conditional weights are equal. The corresponding four third labels are $x+y_j$ in joint label notation. Every other test maps the four labels bijectively to $V$, since its own four primary neighbor classes have the same weights. The four labels sum to zero in $H$, as they do under each projection and the projections together are injective. Consequently they form an affine binary plane. Denote its direction by $D_x\le H$. The third part has the same direction. Define $D_y,D_z$ likewise at all other types.

Every projection must be an isomorphism on every one of these two-dimensional subspaces. Fix one plane and normalize the projection on it to a fixed isomorphism by changing output basis. There are exactly $m^2$ choices for the remaining map, proving the upper bound in the second case. If two directions differ the count is at most $m^2/2$. Indeed, if the planes intersect in a line, an independent new vector must map outside a specified line with probability $1/2$. If disjoint the second restriction is invertible with probability $6/16$.

Three pairwise disjoint directions (intersections zero) leave at most $9m^2/64$ choices. After fixing the first isomorphism the second is invertible with probability $3/8$. Given both, if the third is disjoint from the sum of the first two, the next probability is $3/8$. If it meets their sum in a line, the common vector has two nonzero components. Their images sum to a nonzero vector with probability $2/3$, and the remaining image then works with probability $1/2$. If the third plane is contained in the sum, it is the graph of an isomorphism. The sum of the two induced maps is invertible exactly when their relative automorphism has no nonzero fixed vector, of probability $2/6$. The last two cases thus cost a factor $1/3$ each as alternatives.

## 4. The two small multiplicities at dyadic $L$

Assume $L=Q$. If $m\le Q/4$ the single-plane bound already suffices. For $m=Q$ we have $s=1$, so for each class triple a cell is a whole joint label. Choose a triple of mutually forbidden types $x,y,z$. If $D_x,D_y$ shared a nonzero $h$, then $z+h$ would be a joint label of forbidden neighbors for both. Since the cell is a whole label class this gives a forbidden triangle of sum $h\ne0$, impossible by §2. Rotate to obtain three disjoint directions and apply §3.

For $m=Q/2$ we have $s=2$. Two different directions suffice by §3 since $m^2/2=Q^2/8$. Suppose all directions are a common $D$. Use $H=V\oplus H'$ identifying $D$ with $V$ and taking $H'$ to be the kernel of the first projection. At each type of second coordinate $u$ on $X$, all its forbidden neighbors on $Y$ have a common second coordinate $w$ and all on $Z$ have $u+w$. The same statement holds cyclically. Thus each type belongs to a unique component indexed by a triple $(u,w,u+w)$. Each forbidden pair stays in one such component by its completion to a forbidden triangle.

Fix a nonempty component. Its mass at any one primary class is the same on all twelve primary classes, and is $a/(4L)$ for $a=1$ or $2$. Indeed in each compatible primary triple it consists of whole matched cell triples, by joint constancy on cells and the definition of the component. Every two primary classes on different parts occur together in such a triple. There are only two cells available per joint label.

If $a=1$, all pairs across the component are forbidden, contradicting incompatible primary triples. If $a=2$, every participating joint label lies entirely in this component. Choose a compatible primary triple there. Any allowed pair of the first two joint labels has actual completions in the indicated third joint label by additivity. Such pairs have positive mass since precisely half are allowed. But the three vertices would have to read three distinct cells of the same two-cell list, by pair avoidance in the actual law. This is impossible. The upper bound for powers of two follows.

## 5. Constructions with an odd factor

For $Q\le2$ use [hole classes §4](hole-classes.md). For $4\le Q<L$, let $D$ be a binary space of order $Q$ and $H=V\oplus D$. Choose $A$ on $D$ with $A,I+A$ invertible. For instance use direct sums of multiplication by the indeterminate modulo $X^2+X+1$ and $X^3+X+1$, since each dimension at least two is a sum of twos and threes.

In addition to the joint label give each vertex one copy coordinate of order $s=L/Q$, uniform independently of its label. Require the labels to add to zero. Write $x=(i,u), y=(j,w), z=(k,u+w)$ at label level. On triples with $w\ne Au$ take a full Latin equation on the copies. On triples with $w=Au$ use a deleted-diagonal idempotent Latin equation on shifted copies. All three pair checks for membership in this latter family agree on additive label triples, since $A,I+A$ are invertible. Each pair determines the missing label and at most one copy.

Choose shifts so a forbidden triangle forces $i+j+k=0$. For $s\ge4$ use [hole classes (3)](hole-classes.md). For $s=3$ index $V$ by the binary expansions $0,1,2,3$ and take
$$
 R=\begin{pmatrix}2&2&0&0\\1&2&1&1\\1&0&2&0\\1&2&1&1\end{pmatrix},\qquad
 S=\begin{pmatrix}0&0&0&2\\1&1&0&2\\0&1&0&1\\1&2&2&0\end{pmatrix}.
$$
On a compatible primary block use the readings $a+R_{ij}, b, c-S_{jk}$ of the three copies $a,b,c$ modulo three. Here $+$ on indices is binary addition. The equality checks on $XY,YZ$ require $b-a=R_{ij}, c-b=S_{jk}$. The check on $ZX$ requires $c-a=R_{i,i+k}+S_{i+k,k}$. The displayed arrays satisfy
$$
   R_{ij}+S_{jk}=R_{i,i+k}+S_{i+k,k}\pmod 3
                        \quad\Longleftrightarrow\quad j=i+k
$$
by the 64 direct checks. Thus every forbidden triangle is additive in the full joint labels. Its second coordinates are necessarily $u,Au,u+Au$.

At each vertex the forbidden neighbor labels run uniformly over one coset of $V\oplus0$. Consequently all $Q^2$ maps $(i,u)\mapsto i+Bu$, for arbitrary binary-linear $B:D\to V$, attain (1) of exact signs. The verification common to both constructions follows in §7.

## 6. Construction at dyadic $L$

Use $H=V\oplus D$ with $|D|=Q=L$, and the full addition table on $H$. Delete exactly those triples
$$
     x=(i,u),\quad y=(j,w),\quad z=x+y,\qquad
                         w=Au+Bi                                  \tag{2}
$$
where $A,I+A$ are invertible and $B:V\to D$ is injective. Take these so $A^{-1}B(V)$ and $(I+A)^{-1}B(V)$ have zero intersection. This is possible in dimension four by writing $D=V\oplus V$, using $A(a,b)=(b,a+b)$ and $Bi=(i,0)$. In dimension five use the quotient by $X^5+X^2+1$ with $A$ multiplication by $X$ and take $B(V)$ spanned by $X(1+X)$ and $X^3(1+X)$. The two inverse images have bases $1+X,X^2+X^3$ and $X,X^3$. For larger dimensions extend the four-dimensional example by direct sums as in §5.

At fixed $x$, the deleted neighbors on $Y$ form a coset of the graph of zero from $V$ to $D$. At fixed $y$ the deleted neighbors on $X$ form a coset of the graph of $A^{-1}B$ and at fixed $z$ a coset of the graph of $(I+A)^{-1}B$. These three directions form a direct sum. All three deleted pairs in a triangle force $z=x+y$ because at $x,y$ the candidate third labels lie in cosets of disjoint directions containing $x+y$. Therefore all projections invertible on the three directions work, giving exactly $Q^2(3/8)^2$ normalized choices.

## 7. Verification and physical separation

In §§5–6, every joint label is uniform on its part, the allowed degree is $1-1/L$ and the label sum on actual triples is zero. At fixed vertex the forbidden neighbors on either opposite side have total mass $1/L$ and each proposed projection divides that mass equally over $V$. Also every forbidden pair belongs to forbidden triangles of total third mass $1/(4L)$. For §5 this follows from the one shifted copy for the forced third label. For §6 there is one admissible third vertex for the forbidden triangle. Consequently the three forbidden tests together have independent-vertex mass $1/(4L^2)$ and imply compatibility for every projected test. Thus the product expansion in [exact signs §4](exact-half-signs.md) gives equality for each using vertex signs $(-1)^{Q_0(\pi(x))}$ and cyclically. Grow the table and optionally multiply by a three stars colour as in hole classes §3.

For any of the limiting systems in §2, independent labels give a uniform sum in $H$. Distinct normalized projections have distinct kernels, each of relative size $1/4$, meeting in relative size at most $1/8$. Their answers therefore disagree with probability at least $1/4$ before the three pair exclusions. The latter cost at most $3/L$ by a union bound. Shadow triangle frequencies are proportional to the allowed type frequencies by the cut limits, so the answers remain separated, including when $L=16$. This proves (1).

In particular for a distribution on tests with uniformly vanishing actual errors and mean positive proportion tending to the envelope, there is a bounded partition with vanishing common-triangle disagreement within parts after discarding $o(n)$ letters. Use the maximal-list argument of [joint frame excess §5](frame-joint-excess.md), now with separation threshold $1/32$. Indeed the uniform lower bound discards only $o(1)$ test mass to reach uniform near-attainment. A maximal separated list is bounded by (1), and every retained test is uniformly within $o(1)$ disagreement of some list member by §2 and the gap $1/4-3/L$. On a common subsequence their joint quotient has at most $4Q$ labels. Markov's inequality for the mean answer error conditional on a physical letter gives the claim. As usual the error event includes the condition that the queried triangle is present. This controls the test family and does not bound the number of four-entry witnesses from below.
