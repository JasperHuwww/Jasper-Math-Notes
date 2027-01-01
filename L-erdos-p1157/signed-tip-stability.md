# Equality in the signed triangle test forces a four-class table

[PROOF, local hand draft] The only analytic hypothesis is common positive constant cut density for all three shadows. This applies at the subcubic half cap. All maps and signs may depend on the input table.

## 1. Statement

Let $a,b,c$ in [phase triangles](phase-triangles.md) be **real** signs. Call a loose triangle positive if the product on its three meeting pairs is $+1$. Suppose the product on each actual entry is $+1$, allowing $o(n^2)$ exceptions. Then the positive proportion is at least $1/4-o(1)$. If it is $1/4+o(1)$ there are maps
$$
             i:X\to V,\quad j:Y\to V,\quad k:Z\to V,\qquad
             V=\mathbb F_2^2
$$
with all class sizes $n/4+o(n)$ and
$$
                      i(x)+j(y)+k(z)=0                             \tag{1}
$$
on all but $o(n^2)$ actual entries. In fact up to changing $o(n^2)$ signs there are three arbitrary vertex signs $l_X,l_Y,l_Z$ with
$$
  a(x,y)=l_X(x)l_Y(y)(-1)^{[i(x),j(y)]+Q(j(y))},                   \tag{2}
$$
and its cyclic rotations. Here $Q(v)=1_{v\ne0}$ on $V$, with polarization $[v,w]=v_1w_2+v_2w_1$. Conversely these conditions suffice.

For instance on the full table of addition on $V$ times any growing group one can take the classes to be the coordinates in $V$. At the subcubic half cap take [three stars](three-stars.md) above a sequence of such base tables. These examples show sharpness in both settings. A statement that follows directly for **vertex** signs is given in §6.

## 2. Equality in the trace argument

The bound follows from (5) of the phase note by ignoring the $O(n^2)$ actual triangles. Delete the exceptional entries first. Take the restricted matrices of §3 there, with diagonal normalized to the identity, and compress at a threshold tending to zero sufficiently slowly. More explicitly, on successively longer tails take thresholds $1/j$ for $j\to\infty$ with the three squared Frobenius norms at most $1+1/j$ and the diagonal normalization factor within $1/j$ of one. Use the zero extensions of the off-diagonal compressions, now denoted $A',B',C'$. Thus they have the positive block matrix of (2) there, and
$$
       \operatorname{tr} A'B'C'\to-1/2,\qquad
       \|A'\|_F^2,\|B'\|_F^2,\|C'\|_F^2\to1 .
$$
Each nonnegative loss in that proof tends to zero. At a positive singular value $s$ of $A'$ the slack in (3) there is at least $s^2/6$ below $1/3$ and at least $(2s-1)^2/6$ above it. There are boundedly many above $1/3$, so exactly four singular values approach $1/2$ and the sum of the squares of all others tends to zero. Apply the same argument cyclically.

Take orthonormal columns $U,V_0$ of the four leading left and right singular vectors of $A'$, **negating** the right ones. Thus $A'=-UV_0^\top/2+o_F(1)$. The four columns of $C'U$ and $(B')^\top V_0$ have norms at most $1/2+o(1)$. The sum of their corresponding inner products tends to one by the trace. Hence each norm tends to $1/2$, and the two lists agree up to $o_F(1)$. Their Gram matrices tend to $I/4$, since all eigenvalues are at most $1/4+o(1)$ and the traces tend to one. There is a common orthonormal list $W$ with
$$
     C'=-WU^\top/2+o_F(1),\qquad B'=-V_0W^\top/2+o_F(1).
$$
Indeed orthonormalize $-2C'U$ and use the exhausted squared norms.

The same factorizations hold with errors $o_{\rm op}(1)$ for the original matrices $A,B,C$ of the phase note. Passing between the trimmed and full matrices costs $o_F(1)$ by the entry bound and the number of removed coordinates. In particular $U=-2AV_0+o_F(1)$, and cyclically. We may replace each frame by a matrix at $o_F(1)$ distance with all entries $O_d(1/\sqrt n)$ by using these formulas with the original frames on the right. Use the same notation. Their column Grams still tend to the identity.

## 3. Physical signs and limiting vectors

Write $u_x,v_y,w_z$ for the rows of the new frames scaled by $\sqrt n/2$. These vectors are bounded, with uniform empirical second moment matrices tending to $I/4$. Put $h(x,y)=-2\langle u_x,v_y\rangle$. Then
$$
       \mathbb E_{x,y} h^2\longrightarrow1,\qquad
       \mathbb E_{x,y} F a h/d\longrightarrow1 .
$$
For the second assertion take the Frobenius pairing of $A$ with $-UV_0^\top/2$, of bounded nuclear norm. By the cut of $F$, $\mathbb E Fh^2/d\to1$ and $\mathbb E F|h|/d=\mathbb E |h|+o(1)$, using finite grids on the bounded vectors. Consequently $\mathbb E F|a-h|^2=o(1)$ and $\mathbb E(|h|-1)^2=o(1)$. The same holds for the other two pairs.

Pass to a subsequence with a limiting law $(u,v,w)$ of the three scaled vectors on a uniform **actual entry**. Its marginal laws are the limits of the uniform vertex laws by the degrees, and every pair has product law by the cuts. On the compact supports we have
$$
  |\langle u,v\rangle|=|\langle v,w\rangle|=|\langle w,u\rangle|=1/2
$$
for every combination from the three supports, by continuity and the pair limits. Every support vector is unit, since integrating its squared inner product against the next law gives one quarter of its squared norm. On the joint support,
$$
       \langle u,v\rangle\langle v,w\rangle\langle w,u\rangle=-1/8    \tag{3}
$$
by the actual sign requirement. Every pair of support vectors on different parts has such a completion, by compactness and pair independence.

## 4. Four orthogonal lines

For any two support vectors $u,v$ in different parts, the vector
$$
                         v-2\langle u,v\rangle u
$$
is a unit vector on the line of their completing $w$. Indeed its inner product with $w$ has absolute value one by (3). For any other $v'$ in the same part as $v$ we have
$$
       |\langle v',v\rangle-2\langle u,v\rangle\langle v',u\rangle|
                    =1/2 .
$$
The second term inside the absolute value is $\pm1/2$, forcing $\langle v',v\rangle\in\{0,1,-1\}$. This argument uses real signs. By isotropy each part therefore has precisely four orthogonal lines, each carrying probability $1/4$. Choose one unit representative per line. Recording the sign of a support vector relative to that representative accounts for the vertex signs in (2).

The three resulting four-by-four sign arrays have entries minus twice the pairwise inner products of the chosen representatives. For each fixed pair of lines the completed line is unique by the reflection formula, and any line giving positive product would satisfy that formula. This is true on all three pairs. Thus the product equals $+1$ precisely on one Latin table of order four.

## 5. Identifying that table

For two distinct column names $j,j'$ and a row name $i$, exactly two symbol names give a negative product when multiplying the two tests with these columns. They are the two table outputs at $(i,j),(i,j')$. Their unordered set is either a fixed pair or its complement, since the ratio of the two product tests, as a function of symbol name, depends on $i$ only by an overall sign. The permutation carrying the first output to the second is therefore a product of two transpositions. Identify row names with outputs at a reference column. The other three columns must then be the three different double transpositions. This gives (1) on suitable names.

The signs in (2) have product $(-1)^{Q(i+j+k)}$ by polarization. Any two descriptions having the same product on **all** class triples differ by vertex signs. For their ratios $a_0(i,j)b_0(j,k)c_0(k,i)=1$, freeze $k$ first to split $a_0$, then cancel to split the remaining two factors consistently.

In the finite sequence, round the scaled vectors to nearest signed representatives. The mean errors tend to zero by the limiting supports, and the class sizes have the required limits. The three approximations in §3 and the sign margins at the representatives give (2) up to $o(n^2)$ exceptions. The table assertion follows by taking products on actual entries, since a shadow edge has just one owner. A subsequence with a fixed positive minimum total error would contradict this argument, so the conclusion holds along the original sequence.

Conversely the three class labels on shadow triangles are asymptotically independent uniform. Count triangles with each prescribed class triple by the cuts and telescope. Thus $1/4+o(1)$ are positive. Changes on $o(n^2)$ shadow pairs affect only $o(n^3)$ triangles.

## 6. Six vertex signs

For any assignment of one sign $s$ to each individual vertex, at least $1/4-o(1)$ of loose triangles have an even number of negative vertices. Indeed use $a(x,y)=s(x)s(c)$ for the owner $c$ of $(x,y)$, and the cyclic rotations. These satisfy the actual product constraint and their triangle product is the six-sign product. Equality forces the four classes of §1. Conversely whenever (1) holds, label each vertex by $(-1)^{Q(\text{its class})}$. On an actual pair the owner's class is the sum of its two input classes up to the stated errors, so (2) holds with trivial gauges. Thus the asymptotic minimum over vertex signings is $1/4+o(1)$ exactly for sequences admitting (1). There is also a description of the possible additional signs. Write $r_X,r_Y,r_Z$ for the vertex signs divided by their displayed quadratic choices. Then there are two triples of vertex signs $A,B$ with product one on all but $o(n^2)$ actual entries for each triple, and
$$
                       r_X=B_X,\qquad r_Y=A_Y B_Y,\qquad r_Z=A_Z .
$$
Indeed, from (2) on actual entries one can take
$A=(r_X l_X,l_Y,r_Z)$ and $B=(r_X,r_Y l_Y,l_Z)$. Conversely take these two sign triples and put $l_X=A_X r_X,\ l_Y=A_Y,\ l_Z=B_Z$. On actual entries $r_X r_Z=l_Xl_Y$ and $r_Yr_X=l_Yl_Z$, and the third identity follows by multiplication. This proves sufficiency as well, with the same asymptotic error convention.

## 7. A boundary example below half without uniform cuts

The cut hypothesis cannot be dropped even if we retain subcubic BES count and regular degrees, and even for the six-vertex parity test. Fix $l\ge1$. On each side take the product of $V$ and $\mathbb F_3^{3l}$. Encode $j\in V$ by $\lambda(j)$, consisting of $l$ copies of the three nonzero binary linear readings, written as ternary digits $0,1$. Distinct words differ on exactly $2l$ coordinates.

Take the entries $((i,u),(j,v),(k,w))$ with
$$
      i+j+k=0,\qquad
      (u_r+\lambda(j)_r,v_r,w_r)\ \text{pairwise distinct for all }r.
$$
This is partial Latin, of density $(2/3)^{3l}$. Each pair determines the missing class, and the missing digit in each coordinate is unique when the other two readings differ. For a general shadow triangle the tests therefore require coordinatewise
$$
          u+\lambda(j)\ne v,\quad u+\lambda(i+k)\ne w,\quad v\ne w.
$$
If the two offsets agree there are six choices of digits. If they differ, for each $u_r$ the two lists of eligible digits have size two and intersection size one, giving $3(4-1)=9$ choices. Thus the number of shadow triangles per class triple is $6^{3l}$ for zero sum and $6^{3l}(9/4)^l$ for nonzero sum.

Now take the direct product with one colour of a growing three stars table. The order grows, the three degrees are regular at density $(2/3)^{3l}/2$, and the count of four entries on at most seven vertices is subcubic. Indeed, the ordered square counts including repeats multiply under products and those in the growing factor are subcubic on all axes. Shadow triangles also multiply, and actual entries form a vanishing fraction. Apply the vertex signing $(-1)^{Q(i)}$ in each part. The actual owners always satisfy the class equation, so the positive limiting proportion is precisely
$$
                   \frac{1}{1+3(9/4)^l}.
$$
At $l=1$ this gives $4/31$ at density $4/27$. These limits can be arbitrarily small at correspondingly small **fixed** positive densities. There is no contradiction to a density-dependent lower bound from triangle removal. In particular $1/4$ would be an invalid reference minimum for profile tests on arbitrary regular tables below half.
