# An ordered cube excludes a dense family of sign-reversing reflections

[PROOF, provisional hand proof] This note is a finite group lemma. For applications to the two-shape test see [row images](row-images.md). No quasirandomness, theorem on progressions or restriction on the power maps is used.

## 1. Statement

Let $L$ be a finite group, $A\subseteq L$ of density $\delta$, and $w:L\to\mathbb R$ nonzero at every point of $A$. For $s\in L$ put $R_s(t)=s t^{-1}s$. Then
$$
 \boxed{\quad \Pr_{s,t\in L}\{s\in A,\ w(R_s t)\ne-w(t)\}
                              \ \ge\ \delta^8/29 .\quad}          \tag{1}
$$
All unrestricted variables are independent and uniform. For $w=1_A-1_M$ with $A,M$ disjoint, this implies
$$
 \Pr_{s,t}\{s,t\in A,\ R_s t\notin M\}
       \ \ge\ \delta^8/116-\tfrac{\delta}{2}(|M|/|L|-\delta)_+ . \tag{2}
$$
Indeed $R_s$ is an involution. At fixed $s$ the sign failure set is contained in the union of $A\triangle R_s M$ and $M\triangle R_s A$. The two differences have equal cardinality $2|A\setminus R_s M|+|M|-|A|$. This proves (2). In particular when the sizes agree even an arbitrary target of the same size disjoint from $A$ must miss a positive density of the reflected pairs. The complement of a small $A$ need not have this size. No three-term recurrence theorem for all finite groups follows.

## 2. Interchanging two successive factors

Take independent uniform $u,x,y,z$ and put $q(t)=w(ut)$. Require all eight points
$$
             u,\ ux,\ uy,\ uz,\ uxy,\ uxz,\ uyz,\ uxyz
$$
to belong to $A$. This has probability at least $\delta^8$. Indeed at the last factor $z$ take the two-dimensional ordered cube in $A\cap Az^{-1}$ and use induction and Jensen, starting with the density in dimension zero. The order of the factors is fixed.

Let $E$ denote the probability on the left of (1). When $u,uh\in A$ use the move
$$
                         q(h t)=q(t h^{-1}).                      \tag{3}
$$
For independent uniform $u,h,t$ the event that the two memberships hold but (3) fails has probability at most $2E$. Apply the reflection at $u$ to the input $u t h^{-1}$, obtaining $u h t^{-1}$. Apply the reflection at $uh$ to that point, obtaining $u h t$. Each reflection individually tests a uniform pair of group elements before restriction. Within a larger event we only use this **unconditional** cost.

For any ordered permutation $h,k,l$ of the three increments with $uh,uk,ul,uhk\in A$, we may swap the first two factors in three moves:
$$
      q(h k l)=q(l k^{-1}h^{-1})
              =q(h l k^{-1})=q(k h l).                            \tag{4}
$$
The first move uses the whole factor $h k$. The last two read (3) backwards for $h$ and $k$. We can swap the last two factors in five moves:
$$
      q(l h k)=q(h k l^{-1})=q(k h l^{-1})=q(l k h),              \tag{5}
$$
using (4) with $l^{-1}$ in the middle equality. In (4)–(5) the two arguments of (3) are independent uniforms before restriction. One is a product of one or two of the increments, the other uses the remaining increments with possible inversions, and they are independent of $u$. This also holds with the last input to (4) inverted.

## 3. Reversal

Apply (4),(5),(4) to obtain the successive orders
$$
                       xyz,\quad yxz,\quad yzx,\quad zyx .
$$
The two-letter centres needed are exactly $uxy,uxz,uyz$. No membership of a reversed pair is assumed. The eleven moves imply $q(x y z)=q(z y x)$. But three more moves give
$$
 q(x y z)=q(y z x^{-1})=q(z x^{-1} y^{-1})
                       =q(x^{-1} y^{-1} z^{-1})=-q(z y x),
$$
where the last equality is a single reflection at $u$ on $u z y x$. The same independent-input check applies. Since $q(x y z)$ is nonzero on the eight-point event, at least one test has failed there. The probability of that event is therefore at most $(2(11+3)+1)E$. This proves (1), including groups with many repetitions among the eight points.

The same proof with absolute discrepancies gives
$$
 2\mathbb E_{u,x,y,z}1_{\text{eight points in }A}|w(uxyz)|
                 \ \le\ 29\,\mathbb E_{s,t}1_A(s)|w(R_s t)+w(t)|.
$$
The cube supplies both response signs on the **same word**. It is not necessary to control errors at $t=s$ by the ambient error.

[DATA] [Finite checker](code/check_codex_reflection_cube.py) followed 41,604 closed paths on ten groups, checking the exact uniform distribution of every one of the 29 tested pairs in each group. It checked the cube lower bound for all subsets on the groups of order at most nine in this sample and 7,055 instances of (2) against a largest-weight target of each allowed size. These checks do not replace the proof.
