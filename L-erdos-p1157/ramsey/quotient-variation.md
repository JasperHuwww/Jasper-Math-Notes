# Variation inside a finite binary quotient

[Provisional hand proof.] Use the three finite optimizations of [quotient schedules §2](quotient-schedules.md). The common completion at zero is part of each program. The point supports can be compressed to **at most 64 choices per point**, with a common constraint on where chart and matrix choices may vary. This concerns the law at each quotient point. The matrices at different points need not agree.

## 1. Simultaneous chart and omission coordinates

Write $Q=\mathbb F_2^k$, $G=\mathbb F_2^2$ in binary digit notation and $T$ for the transposition fixing 1 and swapping 2 and 3. Include at zero the singleton support consisting of the common completion. We can assume the following form, with unchanged objective and endpoint constraints.

* Each letter consists of an intrafibre colour $a$, a bit $s$, an offset $f\in G$ and a matrix $B\in\operatorname{End}(G)$. Charts for colours 0 and 1 are identity. Those for 2 and 3 are $T^s$. The omission at colour $c$ is $f+Bc$.
* At zero, $f=0$ and $B=I$, with either chart bit allowed. On **every** triple $u,v,u+v$, choose supported letters independently, even on repetitions. The sum $M$ of the three matrices is invertible. If any chart bit is one then $M1=1$, including for three ones. Thus the exact rule in this normalization is
$$
   M\in GL(G),\qquad \text{if at least one bit is 1 then }M1=1 .    \tag{1}
$$
If a bit is one the two constants for colours 2 and 3 differ by 1. At a changed position, both tests translate their total reading by the same element of $\{0,1\}$, which preserves their pair of target values. When all bits are zero only the permutation of the constants is needed. This proves sufficiency.

Here is the necessity including the all-one clause. All chart changes per colour below act on both readings and omissions by the same invertible linear map. We may also renumber the physical input at a letter. For such a renumbering multiply each pair coordinate by the product of the two signs of the endpoint renumberings. This is a bijection on allowed options preserving costs, since on three letters every permutation is affine in the cyclic numbering and the shift is uniform. It preserves endpoint centering and the designated role. If several letters merge under normalization, use the induced conditional law given the new letters. The endpoints' zero equations average to the new zero equations, and the designation restriction in the worst case is preserved.

First make the completion's charts identity by independent changes of output. Its four omissions permute $G$ by the repeated triple at zero. Name its colours by those omissions. At every supported letter make the colour-zero chart identity by input renumbering. By [four-palette §2](four-palette.md), comparing the letter to the completion on $(0,u,u)$, the remaining charts are all identity or two of them are a common transposition. For a changed pair of colours $i,j$ the transposition fixes $i+j$. Indeed the role constants on the triple with two identical copies of this letter are the completion's omissions, so the transposition preserves the pair $\{i,j\}$. Every two letters at any nonzero points occur together on some supported triple, using a collapsed triple when the points coincide. Two different changed pairs would intersect in one nonzero colour and have different transpositions. The charts between those two letters at that colour would differ by a three-cycle, excluded by the pair property with colour zero fixed. Hence there is just one possible changed pair. A simultaneous linear change of colour names and output puts that pair at 2 and 3 with transposition $T$.

To ensure one orientation works for all supports, lift to $Q\oplus\mathbb F_2^m$ using the specified supports. Choose $m$ large enough to realize each permitted triple of letters on some actual line. This is possible by giving each of the finitely many triples two fresh independent kernel coordinates for its first two points, their sum for the third. Complete all remaining points arbitrarily from their fibres. All actual lines are legal. Make the majority bit zero by applying $T$ on colours 2 and 3 everywhere if needed. If we flipped, exchange those two colour names as well to restore the identity list of omissions at zero. This does not change the form of the charts.

Every line with a zero bit has a permutation of the four constants by the role property there. Every mixed line also has $M1=1$ in the sense that the constants for 2 and 3 sum to 1. For the other lines let $\pi:G\to\mathbb F_2$ have kernel $\{0,1\}$ and take the sum of $\pi(g_2+g_3)$ over each line. If this sum is one on an all-one line $L$, it remains a line label supported on homogeneous lines, vanishing on mixed lines. In every three-space through $L$ it is affine on the seven nonzero normals, by summing the point values with line indicator $1+u\cdot x$. Its support is a pencil, the four lines missing one point, or all lines. Every supported line intersects $L$, so consists entirely of ones. They cover at least six points. Thus every four-point coset outside the two-space of $L$ has at least three ones, contradicting majority zero. This proves the sum vanishes on all-one lines. Their role constants for 2 and 3 are distinct, so the two original constants sum to 1. Undoing $T$ on that pair preserves the permutation. We have proved the asserted conditions simultaneously, including repeated quotient positions.

Finally $\sum_c g_c$ is constant over each point support by comparing the line sums for two choices at that position. At zero its value is zero. As a function of $u$ it is linear by the vanishing sum on every line. Add this function to the omission for colour zero, changing no line constants. Every list of four omissions now sums to zero, which is exactly the affine form $f+Bc$. This proves (1).

## 2. A single direction for all matrix variation

The six elements of $GL(G)$ have 15 distinct pairwise sums. To see it, the two nonzero distinct columns determine a matrix. A nontrivial four-term zero sum among the six matrices would give a two-term zero sum by taking the complement, since each nonzero column value occurs twice at each position. In particular any nonzero difference $D$ between allowed invertible matrices determines the unordered pair uniquely.

At any point, two different supported matrices give $I+D$ invertible by (1) on the collapsed line using both. There cannot be three distinct matrices $B_1,B_2,B_3$ there. Otherwise $I$, $I+B_1+B_2$, $I+B_1+B_3$, $I+B_2+B_3$ are distinct invertible matrices summing to zero. And if two different points have two matrices each, vary the choices independently on their common line. Different nonzero differences would again give a four-term zero sum. Thus all variation within supports uses a **single** nonzero difference $D$ and each varying point has at most two matrices. This proves the claimed support cap $4\cdot2\cdot4\cdot2=64$.

Every line through a varying point has all its matrices in $\{I,I+D\}$ by uniqueness of the pair. This includes all collapsed choices. If a bit one is available anywhere, then every line through that point using that bit has $M\in\{I,T\}$. In the presence of matrix variation this forces $D=I+T$. For distinct nonzero points fix the bit-one letter and vary the other point. For a common point use the two matrix choices there on a collapsed line, including the bit-one letter. A bit one at zero works by the same collapsed test. Thus whenever a bit one is available every line incident to a point allowing it has all its matrices in $\{I,T\}$, also when a different letter with bit zero is used there.

With no variation take $D=I+T$ if some bit is one, otherwise any difference of $I$ and another invertible matrix. The following structure works for any such choice.

## 3. Where variation can occur

For one representative matrix $B_u$ per point set
$$
   F(u)=[B_u+I]\in \operatorname{End}(G)/\langle D\rangle,\qquad
   H=\{h:F(x+h)=F(x)+F(h)\ \text{for all }x\in Q\} .
$$
Here $F(0)=0$ and the definition is independent of the representatives. The set $H$ is a subspace, by applying the translation identities in succession. It consists exactly of the points whose incident sums all belong to $\{I,I+D\}$. In particular **all** points carrying a nonconstant matrix law or a bit-one letter lie in $H$. One can add a linear matrix-valued function to $B$ without changing any constraint or price. First use such a function to lift and cancel $F|_H$. Then $F$ factors through $R=Q/H$ with no nonzero additive direction there.

In fact after a further linear correction the following description holds.

* On $H$ every matrix is either $I$ or $I+D$.
* On every coset outside $H$ the matrix is constant, and no bit one is possible.
* With one matrix per nonzero point of $R$, the sum on each line of $R$ is invertible. Every nonzero point of $R$ has a line whose sum is outside $\{I,I+D\}$.

To prove the second assertion take a linear section of $R$ and write $B_{r+h}=A_r+b_r(h)D$ for $r\ne0$, $h\in H$, taking $A_r$ at $h=0$. Draw an edge between $r,s$ when
$$
                     F(r)+F(s)+F(r+s)\ne0.                        \tag{2}
$$
This means that $A_r+A_s+A_{r+s}$ is outside $\{I,I+D\}$. Adding $D$ would make it singular by uniqueness of the invertible pair. Therefore
$$
                b_r(h)+b_s(j)+b_{r+s}(h+j)=0
                      \qquad(h,j\in H)
$$
on every such edge. Since the three functions vanish at zero, they are a single linear function.

The graph in (2) is connected on the nonzero points if there are any. Every nonzero point has a neighbour by construction. If $v,z$ belonged to different components, choose a neighbour $w$ of $v$. The points $v,w,v+w$ all belong to one component. The defects on $(v,z)$ and $(v+w,z)$ vanish, so the defect on $(w,v+z)$ equals that on $(w,v)$ and is nonzero. Thus $v+z$ lies in the component of $v$. Interchanging $v,z$ gives the contradiction. It follows that all $b_r$ are a common linear function. Extend it from $H$ by zero on the section and remove its multiple of $D$. This proves all assertions, including the trivial quotient case where no second correction is needed.

Conversely, using the displayed structure with $B_0=I$, lines with three distinct nonzero cosets have the prescribed invertible sums. With repeated cosets the two outside contributions cancel or all matrices are in $\{I,I+D\}$, again giving an invertible sum. Bits one are allowed only on $H$ and only for $D=I+T$. Their incident sums then fix 1. Offsets and intrafibre colours are unrestricted by legality. The sign constraints in the program still have to be imposed.

## 4. Rounding with a fixed support cap

In [quotient schedules §6](quotient-schedules.md) one may replace $27|\mathcal A|/M$ by $432/M$ in local-price units, or $8/M$ in $B/N^2$ units. Use the normalization in §1 first. For a law on $m\le64$ letters round the masses times $M$ down, then round up the $r$ largest fractional parts, where the sum of the fractional parts is $r$. The sum of the largest $r$ parts is at least $r^2/m$. Thus the total variation loss is at most $(r-r^2/m)/M\le16/M$. Apply the independent couplings on the three positions. This estimate does not by itself make the finite programs inexpensive.

## 5. Applying the global flag

Apply [matrix flag §§1–3](matrix-flag.md) on $R$ in §3, extending its shear by zero on $H$. Thus when there is any variation one can search using a first layer $H$ with two possible matrices per point followed by deterministic layers with two possible values per layer. When $R$ is nontrivial it has dimension at least two by (2). In this case $|H|\le |Q|/4$, so at least three quarters of the quotient positions have a fixed matrix and a zero chart bit. In the other case all nondegenerate line matrices are already in one pair. This does not link the offsets or intrafibre colours at different positions.
