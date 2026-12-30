# A three-class criterion for monochromatic Latin rectangles

[PROOF, provisional hand proof] We work in a partial Latin table of order $m$. A letter $s$ interchanges the row and column of every $s$ entry. Write $P_s$ for this partial involution. Products act from the rightmost factor first. For $s\ne t$ let $f(s,t)$ be the fraction of all rows lying on intercalates between $s,t$, and put $f(s,s)=0$.

## 1. Statement

Suppose there are three disjoint sets $A,B,C$ of labels, each of size at least $\delta m$, with
$$
      \mathbb E_{s\in D,t\in E}(1-f(s,t))=o(1)
              \qquad(D,E\text{ distinct in }\{A,B,C\}).           \tag{1}
$$
Then in **every** fixed finite colouring of the occupied positions there are $\Omega_{\delta,q}(m^3)$ monochromatic nontrivial matched rectangles in the row-column projection, where $q$ is the number of colours. In particular (1) is impossible for a table carrying even one odd signing in that projection. This also applies if a small enough positive constant depending on $\delta,q$ replaces $o(1)$ in (1), by a diagonal argument.

In fact the repeated label and all four entries can be required to belong to $A$. We do not assume high intercalate counts *within* $A$ or a near-full table outside these classes. The external input is [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on a four-partite tetrahedron.

## 2. Two paths around a rectangle

Complete the matchings separately to involutions interchanging the two parts, using the same notation. A uniformly sampled vertex of a prescribed part and two independently sampled letters in distinct classes admit an actual interchange $P_sP_t=P_tP_s$ at that vertex except with probability $o(1)$. Indeed an original intercalate suffices, and the same fraction holds on columns. A single uniform letter from any class is defined in the original table on a uniform input except with probability $o(1)$ by (1).

We use independent uniform rows $z,z',w$ and columns $y,y',v$. Require the following eight positions to have letters in the indicated classes, writing $a,h,c,s$ for individual letters of $A$.
$$
\begin{array}{c|ccc}
 & y&y'&v\\\hline
 z   &a&s&B\\
 z'  &h&c&B\\
 w   &C&C&\cdot
\end{array}                                                       \tag{2}
$$
This has probability at least $\delta^{12}-o(1)$. Indeed, at fixed $w,v$ form the zero-one kernel of the three class tests at $(z,y),(z,v),(w,y)$. Its mean averaged over $w,v$ is at least $\delta^3-o(1)$ by near-full incidence of each class at its vertices (in mean). The four-cycle inequality and Jensen give the claim.

Write $Q$ for the two moves by the $B$ letters along $z,v,z'$, and $R$ for the two moves by the $C$ letters along $y,w,y'$. Thus $Qz=z'$ and $Ry=y'$. Off an exceptional probability $o(1)$ on (2),
$$
\begin{split}
 P_h z &= Q^{-1}y,\qquad P_c z=Q^{-1}y',\\
 P_c z &= Q^{-1}R y=R Q^{-1}y=R P_h z,\\
 P_aP_hP_c z &= P_a R z=R P_a z=y'=P_s z .
\end{split}                                                       \tag{3}
$$
The first line commutes $Q$ with $P_h$ and $P_c$ at $z$. The second commutes $R$ with $Q^{-1}$ at $y$. In the third line commute $R$ with $P_h$ and $P_a$ at $z$. The other path $P_cP_hP_a z=P_s z$ holds by construction.

Here are the multiplicity details. For each interchange of two words, the edges specifying the letters of those two words form a forest on the six formal vertices in (2). For $Q$ against $h$ or $c$ this is a three-edge path. For $Q^{-1}$ against $R$ it consists of two disjoint paths. For $R$ against $a$ or $h$ it is again a three-edge path. On actual positions, their letters together with the starting vertex have atom probabilities at most $m^{-j-1}$ for $j$ edges. Root its component at the starting vertex and choose one root in each other component. The Latin property determines all descendants. The starting vertex may also be isolated. At each individual interchange the prefix is a bijection for fixed letters. Hence the same bound holds at the new start with all those letters, and summing out unused letters allows (1). The argument also permits requiring any fixed number of individual steps of those words to be original. In particular $P_c z$ and $P_h P_c z$ are actual by this argument (for the latter use the two edges specifying $c,h$). All steps in the two three-letter words from $z$ in (3) and its reverse are actual, since the last image $y'$ in (3) already belongs to the actual $a$ matching. Equivalently one can use the three-edge forest for $a,h,c$.

## 3. Transporting both paths to fresh rows

For each $j$ let $U_j=P_h P_j$ on rows. Call a step of $U_j$ actual if both edges are original, and use the inverse convention for a backwards step. By (3),
$$
                  U_c U_a z= U_a U_c z=U_s z .                    \tag{4}
$$
For fixed $z,h,a,c$ the actual path $P_cP_hP_a z$ determines the column $y'$ and hence the letter $s=s_{z,h}(a,c)$ if the closing position exists. It also recovers $y,z'$. This definition does not use either helper path.

Draw two further independent uniform letters of $B$ and let $V$ be the corresponding two-step product on rows. Put $x=Vz$. With loss $o(1)$, the same equations hold at $x$, with both composite steps and $U_s$ actual. Indeed commute $V$ through each of the two words $P_cP_hP_a,P_aP_hP_c$ and through $P_s$ at $z$. In each test the letters of one word and $z$ are dominated by the uniform law by the forest argument. Adjoining the two independent letters has bounded cost, so the same reasoning applies to all steps, including the final application of $P_h$ (for the latter use just $z,h,s$ and the new letters). Require also the two moves defining $Vz$ to be actual. For any prescribed $x$ and fixed $z$ the number of such choices of the new letters is at most $m$.

We have thus obtained $\Omega_\delta(m^5)$ distinct tuples $z,h,a,c,x$. Indeed the original sample has six vertices and two further letters, and given this tuple there are at most $m^2$ choices for $v,w$ and $m$ for the further letters. Fix $z,h$ supporting $\Omega_\delta(m^3)$ distinct triples $a,c,x$. All uses below of $s(a,c)$ refer to this fixed pair $z,h$.

## 4. A tetrahedron with two tests of the same label

Write the cell in row $t$ and column $P_h u$ as $[t,u]$ for rows $t,u$. From the preceding triples put
$$
                       b=U_a x,\qquad d=U_c x.
$$
The cell $[x,U_s x]$ has label $s\in A$. Fix a colour occurring on this cell for $\Omega_{\delta,q}(m^3)$ triples. On four independent parameters $a,c,b,d$ (two letters and two rows), put
$$
       x_1=U_a^{-1}b,\qquad x_2=U_c^{-1}d,\qquad
       u_1=U_c b,\qquad u_2=U_a d .                               \tag{5}
$$
Require the four cells $[x_i,u_j]$ to be actual, have letters in $A$ and have this colour. On $[x_1,u_1]$ and $[x_2,u_2]$ require in addition that the actual label be $s(a,c)$, with that function defined. These are four face tests, omitting $d,b,c,a$ on the first diagonal and then the off-diagonal in order. The common label is tested from $a,c$ on both relevant faces. For the triples retained above, $x_1=x_2=x$ and $u_1=u_2=U_s x$ by (4) at $x$. Thus all four tests pass.

These rooted tetrahedra are face-disjoint. Given $a,c$ and either row one recovers $x$. Given $a,b,d$ one recovers $x$ and then $c$ from the actual step $U_c x=d$. Given $c,b,d$ the other recovery is identical. Removal therefore gives $\Omega_{\delta,q}(m^4)$ accepted tuples. We may include on the faces the requirement that the four individual steps in (5) are actual, as they are on the rooted tuples.

For fixed $a,c,b$ at most one $d$ makes $x_1=x_2$. Distinct rows imply distinct columns by the actual common label. Each ordered output has at most $m$ preimages. Given $a$, recover $b$ from $x_1$, then $c$ from $U_c b=u_1$ by actuality and finally $d$ from $x_2$. This gives the claimed count, also for unordered rectangles by the bounded number of orders.

The proof does not give (1) merely from a positive density of triangles in the graph of high pairs. In (2) helpers on opposite sides have to commute even where the two labels do not touch in the diagram.
