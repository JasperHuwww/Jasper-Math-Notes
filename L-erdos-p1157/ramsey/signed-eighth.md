# The sharp signed intercalate bound and all equality cases

[Finite local proof for independent review. This uses the reversed words and the signed rectangle of the BES session's §12.753, together with the common-input comparison of Ramsey 1128. No removal theorem, limit or group hypothesis enters the finite inequality.]

## 1. Statement

Let $T$ be a full Latin table with parts $X,Y,Z$ of common positive order $n$. Give every cell an arbitrary sign bit in $\mathbb F_2$. Write $H_s:X\to Y$ for the bijections indexed by labels $s\in Z$. Choose independent uniform $s,t,x$ and put $p=H_s^{-1}H_t$. Set
$$
 \delta=\Pr(p^2x\ne x),\qquad
 \eta=\Pr(p^2x=x\ \text{and the four sign bits sum to zero}),
 \qquad \lambda=\delta+\eta.
$$
On return the cells have rows $x,px$ and labels $s,t$. Counts include multiplicities, so $s=t$ contributes to $\eta$. We prove
$$
                \boxed{\lambda\ \ge\ 1/8+\delta/112.}                  \tag{1}
$$
In particular at most $7/8$ of all samples return with negative sign product. This proportion is attained. The coefficient of $\delta$ in (1) is only a convenient choice.

**Equality at $1/8$.** After relabelling the parts, the table must be $z=x+y$ on a binary vector space $G$ of dimension at least three. There must be a surjective linear map $\pi:G\to\mathbb F_2^3$ and functions $a,b,c:G\to\mathbb F_2$ such that the sign bit at $(x,y)$ is
$$
  L(\pi x,\pi y)+a(x)+b(y)+c(x+y),\qquad
  L(u,v)=\sum_{i\le j}u_i v_j+\sum_{i=1}^3 u_i\!\!\prod_{j\ne i}v_j .    \tag{2}
$$
Conversely every such example gives $\lambda=1/8$. The small twist in (2) also gives the lower construction in [ambient injective §2](ambient-injective.md).

## 2. Three families of symmetric matrices

For an arbitrary triple of vertices $(x,y,z)$ take the three cells determined by its three pairs. They either coincide or are three different corners. Set $U(x,y,z)=1$ if they close to an intercalate, including the coincident case, and zero otherwise. For distinct corners, closing means that the three other coordinates in those cells form a fourth cell. Put $V=0$ off closure. On closure put $V=+1$ for negative product, $-1$ for positive product, with four copies of the same sign in the coincident case. Put $D=1-U$. These definitions are invariant under permuting the parts. Their means on independent uniform triples are
$$
           \mathbb E U=1-\delta,\qquad
           \mathbb E D=\delta,\qquad
           \mathbb E V=v=1+\delta-2\lambda .
$$
Indeed, for the matching $t$ at $(x,y)$ and the label $s=z$ the test is precisely return under $(H_s^{-1}H_t)^2$. Given $x$, varying $y$ ranges once over $t$.

Fix one part and one vertex in it. Identify the other two parts via its matching. The three resulting matrices are symmetric. For instance at fixed label $a$ use entries $V(i,H_a j,a)$ on $X^2$. The test on $i,j$ is that the two cross labels of these $a$-cells coincide, with the indicated sign if so. At fixed column $w$ we may index the two slots by labels, using $V(H_i^{-1}w,w,j)$. The return test becomes
$$
             H_iH_j^{-1}w=H_jH_i^{-1}w .
$$
All identifications here are bijective, preserving uniform measures.

Use uniform probability for each free vertex of a graph count, with repetitions. Write $C_4(A)$ for the mean product on the four edges of a cycle, $\tau(A)$ for that on a triangle, and $P_3(A)$ for that on a path of three edges. We average these numbers on a uniform choice of fixed part and fixed vertex in that part, writing a bar for this average. Write $d_i$ and $v_i$ for the row means of $D$ and $V$ in the sampled slice. Use
$$
   q=\mathbb E d_i^2,\quad r=\mathbb E(\mathbb E_i d_i)^2,\quad
   t=\overline{\tau(D)},\quad p_3=\overline{P_3(D)} .
$$
Here the inner expectation in $r$ fixes the slice.

## 3. The same slices in a rectangle and in a triangle

We first show
$$
   2\overline{C_4(U)}+2\overline{C_4(V)}+\overline{\tau(V)}
             +3\delta-9q+5t+\mathcal F\le3,                          \tag{3}
$$
where $\mathcal F\ge0$ is specified below. We give details to make clear that the matrices on the two sides can be identified after averaging. The rectangle argument comes from [label transport §§6–7](../label-transport.md) and [signed returns §7](signed-returns.md).

Lift each part by one bit. In this paragraph and the rest of §3 use $H_{s,e}$ for the lifted matching $(x,h)\mapsto(H_sx,h+e+\mathrm{signbit}(x,H_sx))$. Suppress bit indices on lifted names. All maps intertwine the flip $Q$ and the lift is a full Latin table. At lifted cell $(u,w)$ of label $s$, for a new label $a$, compare
$$
                  H_a H_s^{-1}w \quad\text{with}\quad Q H_s H_a^{-1}w.
$$
Their old coordinates agree exactly when the projected $U(u,w,a)$ is one. The two lifted values agree exactly when the projected $V(u,w,a)$ is $+1$. Indeed the difference of the two bits on a projected return is one plus the four old cell bits. In particular these scores ignore the new bit indices.

Take independent uniform lifted labels $b,o,c$. Put $R=H_bH_o^{-1}H_c$ and $R'=H_cH_o^{-1}H_b$. At fixed labels let $f$ be the probability that $R$ and $R'$ have identical outputs at a common uniform input. Let $P$ be the mean over the labels of the probability of equal output **cell labels** when the two input rows are independent uniform. For conditional label laws $p,q'$ the common-input coupling has agreement probability $f$. Every atom of $(p+q')/2$ is at most $(1+f)/2$, by inclusion-exclusion. Consequently
$$
           2p\cdot q'\le 2\|(p+q')/2\|_2^2\le 1+f^2 .                 \tag{4}
$$
The second bound maximizes squared mass by putting up to the cap into a first atom and the rest into a second.

At a fresh uniform lifted column $x$ and independent uniform lifted label $a$ put
$$
 z=H_b^{-1}x,\qquad w=H_o z,\qquad
 u=H_c^{-1}w=R^{-1}x,\qquad y=H_a^{-1}x.
$$
Write $d$ for the label at $(u,x)$. Conditional on $b,o,c$ the rows $u,y$ are independent uniform. Thus $P=\Pr[H_d y=R'y]$. Conditional on $a$, the rectangle on rows $z,u$ and columns $x,w$ is uniform with replacement by the three fresh labels in succession. Apply the comparison above at its four cells. When all four return in projection, their four bit errors compare $H_d y$ and $R'y$. Indeed $(u,x)$ compares $H_a u$ to $Q H_d y$. In $H_a H_c^{-1} H_o H_b^{-1}x$, compare $H_a H_c^{-1}w$ to $QH_c H_a^{-1}w$ at $(u,w)$, then $H_a^{-1}w$ to $QH_o^{-1}H_a z$ at $(z,w)$ by the inverted test, and $H_a z$ to $QH_b y$ at $(z,x)$. The final expression is $Q R'y$ up to the last three bit errors. Hence the sum of the two rectangle products of $U,V$ is at most twice the label agreement indicator. If any test fails in projection both products vanish. Averaging proves
$$
      \mathbb E_{a\in Z}\big(C_4(U_a)+C_4(V_a)\big)\le2P
                                     \le 1+\mathbb E f^2 .             \tag{5}
$$
The left side uses the original slices at the label axis.

For the other axis put $P_i=H_iH_o^{-1}$ acting on lifted columns. At a uniform column $w$, compare successively
$$
 P_bP_c w,\qquad QP_bP_c^{-1}w,\qquad P_cP_b^{-1}w,\qquad QP_cP_bw .
$$
This compares $R$ and $Q R'$ on the common input $H_o^{-1}w$. The three tests are the edges $(c,o),(b,c),(b,o)$ of the **column** slice at $w$. For the middle test apply $P_bP_c^{-1}$ to both terms. The outer tests use the individual squares. In each comparison agreement of projections has score $U$ on that edge and exact agreement has score $V=+1$. Thus if $j$ edges have $D=1$, twice the indicator of agreement between $R$ and $R'$ is at most
$$
                   1-\prod_{\triangle}V-1_{\{j=1\}}+1_{\{j\ge2\}} .
$$
For $j=0$ equality holds because of the one final flip. For $j=1$ the projected endpoints differ. For $j\ge2$ the bound is two. On the column slices the probabilities of exactly one and at least two failures are $3\delta-6q_Y+3t_Y$ and $3q_Y-2t_Y$, where $q_Y,t_Y$ denote the moments restricted to that axis. This follows by expanding the three pairwise products of $D$ and the triple product. Therefore
$$
           2\mathbb E f\le 1-\mathbb E_{w\in Y}\tau(V_w)
                                      -3\delta+9q_Y-5t_Y .
$$
Combine this with twice (5) and average the argument over all six permutations of the parts. Each axis is the fixed label and the fixed column equally often. This proves (3) with $\mathcal F=2\mathbb E[f(1-f)]$ including the permutation average.

## 4. Counting the crosses between two edges

In a fixed slice choose four independent indices. Between the two designated $D$-edges $12,34$ there are four possible cross edges. If both designated edges are present and there are $k$ crosses, there are at least $2(k-2)$ triangles on the four formal indices. For $k=3$ there are two and for $k=4$ there are four. If one designated edge is absent we can simply bound the left side by counting zero. This argument also holds for coincident sampled values since the count uses formal indices.

In expectation the cross count multiplied by $D_{12}D_{34}$ is $4P_3(D)$ and the designated product averages to the squared slice density. Each of the four possible triangles has probability $\tau(D)$. Hence $4p_3-2r\le 2t$. Expanding $C_4(1-D)$ gives
$$
   \overline{C_4(U)}
     =1-4\delta+4q+2r-4p_3+\overline{C_4(D)} .
$$
In particular
$$
        2\overline{C_4(U)}+3\delta-9q+5t
                 \ge 2-5\delta-q+t+2\overline{C_4(D)}.                \tag{6}
$$

## 5. The square and the deficit

Use each symmetric matrix as an operator with uniform averaging on the input index. The Hilbert-Schmidt norm of a kernel is its root mean square on ordered pairs. Write $J$ for the all-ones kernel. For each slice,
$$
 2 C_4(V)+\tau(V)
 =2\|V^2+V/4\|_{\rm HS}^2-\|V\|_{\rm HS}^2/8 .
$$
Here $\langle V^2,V\rangle_{\rm HS}=\tau(V)$ by symmetry, and $\|V^2\|_{\rm HS}^2=C_4(V)$. Put
$$
   \mathcal S=2\mathbb E\|V^2+V/4-3J/4\|_{\rm HS}^2,\qquad
   \mathcal L=\mathbb E\left[3(v_i-3/4)^2-d_i^2+\tfrac9{32}d_i\right].
$$
The summand of $\mathcal L$ is nonnegative, strictly positive for $d_i>0$. Indeed $v_i\le1-d_i$. For $d_i\le1/4$ use $d_i^2\le d_i/4$. For larger $d_i$ a lower bound is $2d_i^2-(39/32)d_i+3/16$, with negative discriminant.

Since $\langle V^2,J\rangle_{\rm HS}=\mathbb E_i v_i^2$ in a slice and the average squared norm of $V$ is $1-\delta$, expanding the square around $3J/4$ gives
$$
   2\overline{C_4(V)}+\overline{\tau(V)}
    =\mathcal S + 1+\tfrac{21}4(v-3/4)+\delta/8
                                  +3\mathbb E(v_i-3/4)^2 .
$$
Insert this and (6) into (3), using $v=1+\delta-2\lambda$. We get the quantitative statement
$$
    \boxed{\ \tfrac{21}2(\lambda-1/8)
       \ \ge\ \tfrac3{32}\delta+\mathcal F+\mathcal S+\mathcal L
                                     +t+2\overline{C_4(D)}.\ }          \tag{7}
$$
This proves (1). In particular equality at $1/8$ forces $\delta=0$, all row means $v_i=3/4$, every $V^2+V/4=3J/4$, and each individual common-input probability $f$ equal to zero or one.


## 6. Equality forces a binary quotient

Suppose $\lambda=1/8$. Identify the columns with the rows using a reference matching. The permutations of the rows given by the matchings now include the identity. They are involutions and commute pairwise because each relative permutation squares to the identity by $\delta=0$. Their generated group is elementary abelian and acts transitively by Latin completeness. A group element fixing one point fixes the whole orbit by commutativity, hence is the identity. So the group has order $n$ and the $n$ original permutations exhaust it. This identifies the table with $z=x+y$ on a binary vector space $G$.

In any symmetric slice let $B=(J-V)/2$ indicate a positive sign product. This is a binary symmetric matrix with diagonal one. Its row means are $1/8$. Substitution of $V=J-2B$ in the equality $V^2+V/4=3J/4$ shows that
$$
                              B^2=B/8 .                                \tag{8}
$$
Thus the neighbourhoods of a related pair have intersection of density $1/8$, so they coincide. The relation is an equivalence with eight classes of size $n/8$.

At a fixed column $w$ use the label indexing of §2 and call this matrix $B_w$. For each label triple $b,o,c$ the parity of
$$
               B_w(b,o)+B_w(b,c)+B_w(c,o)                              \tag{9}
$$
is independent of $w$. Indeed the comparison in §3 has no projected failure. The common-input equality of the reversed words is exactly odd parity in (9). Its probability $f$ is zero or one, and the column in that test is uniform since the reference matching is bijective. The test indicators do not depend on lifted bits.

For any two columns $w,w'$ the binary difference $B_w+B_{w'}$ therefore sums to zero on every triangle. Fixing one reference vertex in the triangle shows that the difference has the form $h(i)+h(j)$ in $\mathbb F_2$. A nontrivial cut has some degree at least $n/2$, while the support of this difference has maximum degree $n/4$. Thus $B_w$ is the same matrix at every column. The same holds for the analogous fixed-row slices, using the permutation average in (3).

For a square on rows $x,x+d$ and columns $y,y+d$ in $G$, the two labels are $x+y$ and $x+y+d$. The preceding statement at fixed columns shows that for fixed $d$ the parity depends at most on $x+y$. Applying the statement at fixed rows with the two **columns** indexing the row slice shows that for fixed $d$ it depends at most on $y$. Since $x+y$ and $y$ vary independently, it depends only on $d$. Thus $B_w(i,j)=1$ precisely when $i+j\in H$ for some $H\subset G$. By equivalence, $H$ contains zero and is closed under addition. Its index is eight. Choose a linear quotient map $\pi$ onto $\mathbb F_2^3$ with kernel $H$.

## 7. Recovering the signs

The four-term sum of the bit $L$ in (2) in direction $u$ on both axes is
$$
                \sum_i u_i+\sum_{i<j}u_i u_j+u_1u_2u_3=1_{\{u\ne0\}} .
$$
Indeed in the cubic terms the mixed terms containing an input bit cancel in pairs. Hence the actual sign bit plus $L(\pi x,\pi y)$ is a function $F$ with every simultaneous square sum zero. Adding arbitrary functions of either input or the sum preserves this property, as each such value occurs twice. Add functions of the individual inputs to arrange $F(x,0)=F(0,y)=0$.

Taking the shift $x$ and then separately the shift $y$ gives
$$
             F(x,y)=F(x,x+y)=F(x+y,y).
$$
Successive uses give symmetry and $F(x,x)=0$. Taking shift $x+z$ at $(x,y)$ and applying these identities gives
$$
             F(x,y)+F(x+y,z)=F(y,z)+F(x,y+z).
$$
Consequently the operation on $G\times\mathbb F_2$ defined by
$$
              (x,s)+(y,t)=(x+y,s+t+F(x,y))
$$
is associative, commutative and of exponent two with identity $(0,0)$. The projection onto $G$ is linear for this binary vector space structure. Lift any basis of $G$ to obtain a linear section $x\mapsto(x,g(x))$. Then $F(x,y)=g(x)+g(y)+g(x+y)$. Restoring the two input functions proves (2). Conversely (2) gives positive sign product exactly for $d\in\ker\pi$, of probability $1/8$, with all samples returning. This proves sharpness and the classification.

## 8. Finite two-colour counting

In a two-colouring let $M_i$ be the fraction of wholly monochromatic occupied squares of either colour at pivot $i$, including repetitions, in the conventions of [line powers §1](../line-powers.md). Let $\ell_i$ be the mean squared line bias on that axis, using signs $\pm1$. Let $B_i$ count in the same units the event that the two matched signs agree and also the two crossed signs agree, with no comparison between these two pairs. The finite identity there is
$$
          2M_i-B_i=(\ell_j+\ell_k)/2 .
$$
Indeed, for matched signs $b,c$ and crosses $a,A$ the left hand side equals the expectation of $(b+c)(a+A)/4$. The four products each average to the corresponding squared line bias by independence of the two incident cells on that line.

Write $M_*$ for the contribution to $M_i$ from returns, including repetitions, and $M_7$ for the **sum** over axes of the contributions from nonreturns. Thus $\sum M_i=3M_*+M_7$. On a nontrivial return each intercalate occurs four times per axis and its three pairings are the three choices of pivot. When it has two cells of each colour exactly one pairing contributes to the sum of $B_i$. When all four agree all three contribute. The latter rule also works for repetitions, counted once per axis. The sum of $B_i$ on nonreturns is at least $M_7$. Consequently
$$
       4M_*+M_7\ge\eta+\sum_i\ell_i,\qquad
       \sum_i M_i\ge\tfrac34(\eta+\sum_i\ell_i).                        \tag{10}
$$
With $J_T=1-\delta$, (1) gives $\eta\ge(111J_T-97)/112$.

View the table as a tripartite linear triple system. Every four-cell set on at most seven points must have two vertices in each of two parts and two or three in the last, since a singleton part would force four in both others. Thus there are four distinct pairs on the first two parts. A repeated vertex in the last part gives the matching diagonal. With six vertices this is an intercalate. With seven there is just one possible pivot and one repeated diagonal, with two orders. Hence the number $N$ of unordered monochromatic four-cell sets on at most seven points satisfies
$$
     N=n^3(M_*/4+M_7/2)-n^2/4
       \ \ge\ \frac{n^3}{16}\left(\frac{111J_T-97}{112}
                   +\sum_i\ell_i+7M_7\right)-\frac{n^2}{4}.           \tag{11}
$$
The qualitative criterion in [ambient networks §9](ambient-networks.md) works at much smaller positive ambient counts. Formula (11) has explicit finite constants and is sharp in the binary case below.

## 9. The exact two-colour minimum in a binary addition table

For $G=\mathbb F_2^m$, $n=2^m$, the minimum over two-colourings of $G\times G$ of the number of unordered monochromatic squares
$$
                      \{x,x+d\}\times\{y,y+d\},\qquad d\ne0,
$$
is exactly
$$
                      \boxed{\ \max(0,n^2(n-32)/128).\ }              \tag{12}
$$
These are precisely the four-cell sets of §8 in the table $z=x+y$. In particular dimension six is the first dimension forcing one. This statement concerns the tripartite table, with no identification of the three parts.

Indeed all samples return, and $4M_*=\eta+\sum_i\ell_i$ by equality in the counting argument of §8. The lower bound follows from (1). For $m\ge3$ take $\pi$ to be projection onto the first three bits. Use (2) with $c=0$ and take $a,b$ linear with combined rank $\min(2,m-3)$ on $\ker\pi$, for instance the fourth and fifth coordinate respectively, using zero for an unavailable coordinate. If $\pi d\ne0$ the product is negative, precluding a monochromatic square. For $d\in\ker\pi$ the twist is constant throughout the square, so the four cells agree precisely when both $a(d),b(d)$ vanish. Thus exactly $\max(1,n/32)$ differences including zero work at every starting position. Subtract the zero difference and divide by four for the choices of the starting corner. For $m<3$ restrict the order-eight twist to a binary subspace. This proves (12).

For $m\ge5$ a colouring attains (12) if and only if it has the form (2) and is exactly balanced on every row, column and label. Necessity follows from equality in (1), the characterization in §§6–7 and vanishing of the three squared biases. To express the characterization in the original binary coordinates, any three bijections $\alpha,\beta,\gamma$ satisfying $\alpha(x)+\beta(y)=\gamma(x+y)$ are translates of one linear bijection. This follows by setting each input separately to zero. Translations preserve the difference test, so the reconstruction in §7 applies in the original coordinates as well. Sufficiency follows from the same count.

## 10. Finite checks

[Independent finite calculations](check_signed_eighth.py) use rational arithmetic and the six orientations. A run with seed 1129 checked 44 signed tables, 1,776 slices and 2,521,056 reversed-word inputs. It tested (3), the exact expansion of the slack in (7), the row inequalities, all 64 formal edge patterns in §4 and the all-return counting identity. The kernel dimension of the zero square-sum equations agreed with the dimension of the three unary gauges for orders $1,2,4,8,16,32$. Direct enumeration of 593,725 unordered squares in the examples through order 128 gave no monochromatic squares through 32 and then 1,024 and 12,288 respectively. This tests examples of attainability. The lower bound for all colourings requires the proof.

## 11. Prior ingredients and scope

The unsigned all-return characterization in §6 is classical. See [Danziger and Mendelsohn, Intercalates everywhere](https://doi.org/10.1017/CBO9780511526114.009). The three-bit sign is also classical. It is the transpose of the sign in [group crossing §8](group-crossing.md), where the earlier $1/8$ bound concerns all simultaneous steps in abelian groups. The present statistic charges every nonreturn even when a group step would give a negative product. If $R$ reverses the order of the three coordinates, then $L(u,v)=f_{\mathbb O}(Rv,Ru)$ for the octonion multiplication in [Morier-Genoud and Ovsienko, p. 3 and (1.3)](https://arxiv.org/pdf/1003.0429#page=3). Reverse the triangle of the quadratic terms and interchange the two arguments. This also converts the three cubic monomials exactly. The checker verifies all 64 entries. In particular $L$ itself need not satisfy the cocycle identity used for the residual in §7.

The signed inequality, the rigidity argument and the exact two-colour optimization are local deductions. The limited comparison with work on Latin intercalates, twists and monochromatic squares has not established priority. No inference here gives (12) in a nonpartite Steiner triple system, or for arbitrary partial tables.
