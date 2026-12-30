# Fifteen colours force cubic counts in a family of lifts with growing alphabets

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. The model and the result

Fix an integer $m\ge2$ prime to three. Allow an arbitrary finite abelian slot group $G$ of exponent dividing $m$, with order allowed to grow without restriction. Use the nonzero vectors of $V=\mathbb F_2^k$ as base points, $M=2^k-1$, with lines $\{x,y,x+y\}$. An actual point above $p$ has private data including a homomorphism $g_p:V\to G$, and independent uniform slots $Y_p(w)\in G$ for $w\ne0,p$. In other words, the fibre is a Cartesian product of the slot alphabet at each such address with a finite auxiliary set, all fibres of size $b$. The homomorphism can be fixed or depend arbitrarily on the auxiliary data. In odd order it is zero.

Use any transversal Latin table above each base line $B$ with the following rule. The selected data of a point on $B$ comprise its private data and its slots addressed by the other two points of $B$. Two actual inputs complete the selected data of the third using just their selected data. For every $w\notin B$, $w\ne0$, the external slots then satisfy
$$
                     \sum_{p\in B}Y_p(w)=b_B(w).                   \tag{1}
$$
The offset can be an arbitrary function of the selected data of the whole block and the address $w$. Only consistency with unique completion from each pair is assumed.

For a pair $x,y$ of the actual block with third base point $h=x+y$, suppose the colour is given by an arbitrary function of the three letters
$$
         Z_{x,y}=Y_x(y)+g_y(x),\qquad Z_{y,x}=Y_y(x)+g_x(y),
                  \qquad T_h=Y_x(h)-Y_y(h).                      \tag{2}
$$
The function can be different at each line and for each choice of input pair. Its three answers on one block must agree. Changing the order of the pair interchanges the first two arguments and negates the third. There is no linearity requirement on the functions. Arbitrary access to the private data in the colour is not allowed in this theorem.

**Claim.** With at most 15 colours, there are $\Omega_m(M^3 b^3)$ monochromatic four-block sets on at most seven actual points. This concerns the transversal blocks alone and survives adding any further blocks to make a full Steiner system.

In the binary case this is sharp. In [Steiner stars §§7–8](steiner-stars.md) put
$$
       Y_p(w)=(A_p(p+w),L_p(w)),\qquad
       g_p(v)=(0,0,g_p^{\rm old}(v))
$$
over $\mathbb F_2^3$. The two directed bits are read from the last components of the first two letters of (2) and the two disjoint-pair bits from the first two components of the third letter. Equation (1) consists of the four-lift test and the sail test. That example has 16 colours and subcubic count. The present theorem allows arbitrary offsets and arbitrarily large slot alphabets, whereas [sixteen readings](sixteen-readings.md) allows other kinds of observations in one particular host. The two results have different scopes.

## 2. Supports that must cover the input cube

Give each line the roles $X,Y,X+Y$ in that order for the two rows $X,Y$ of its reduced row echelon basis with increasing pivot positions. For a uniform block on a line, the three letters in (2) are independent uniform, even conditional on the private data of the two generating inputs. This follows by sampling those two inputs independently. The whole-block colour distribution is independent of which pair generates it by the Latin property.

Fix a small $\delta>0$ with $63\delta<m^{-8}$ and $\delta<10^{-3}$. Put $\gamma=\delta/1000$ and $\theta=\gamma/100$. Say a colour is active at a line if its probability there is at least $\gamma$. For each of the three choices of pair and each active colour mark a value of an argument in (2) heavy when the conditional probability of that colour at that value is at least $\theta$. Denote the two directed supports by $S_{x,y}$ and $S_{y,x}$ and the difference support by $T_{x,y}$, suppressing the colour and base line. We write $|S|_G=|S|/|G|$. Reversing the input order leaves the directed supports unchanged and negates the difference support. Each support has measure at least $\gamma-\theta$. The probability of a given colour at a nonheavy value of one specified argument is at most $\theta$, counting with the full input denominator.

At **each line and each input pair** at least one active colour has either
$$
 \begin{array}{ll}
 \text{(a)} & \text{a directed support of measure above }0.51,\quad\text{or}\\
 \text{(b)} & \text{a difference support of measure above }1/3-\delta .
 \end{array}                                                       \tag{3}
$$
Indeed, in the absence of (a), two independent first letters lie in at most $15(0.51)^2$ of the corresponding support rectangles on average. Thus with probability at least $1-15(0.51)^2/4>0.024$ at most three active colours are left in the rectangles. In the absence of (b), the third letter then misses their union with conditional probability at least $3\delta$. This gives a probability greater than $0.072\delta$ of missing all active support boxes. But an inactive colour or a nonheavy input in its own active colour costs at most $15\gamma+45\theta<0.072\delta$. This proves (3). The integer step from fewer than four rectangles on average to a positive fraction of inputs in at most three is essential.

Record just the activity flags and truth values of (3) for all roles and colours, including which directed support is large. There are boundedly many records. By the [Graham–Leeb–Rothschild theorem](https://doi.org/10.1073/pnas.69.1.119), every subspace of a sufficiently large fixed dimension contains a four-space $W$ with identical records on all its lines. Averaging over such subspaces shows a positive proportion of the four-spaces are homogeneous. We need no agreement of the actual supports or the colour functions.

In a homogeneous $W$ fix one of the violations in (3) and its active colour, now common in role notation. Write $a,b_*,c,d$ for the four reduced basis rows. One can give $h$ any prescribed role on **all** lines in $W$ through it. For roles 1, 2 and 3 take $a$, $d$ and $a+b_*+c+d$ respectively. For the last choice the other basis vector of the spoke after removing the first pivot has its pivot in one of the last three pivot columns. At that column $h$ has a one, so $h$ is the sum of the two reduced rows. For the first two choices the corresponding reduced basis contains $h$ directly. These observations use that row reduction inside a reduced basis composes with the ambient row reduction.

## 3. Large directed supports

For violation (a), choose $h$ in the target role of the large directed input. In the three-dimensional quotient $W/\langle h\rangle$ take any line, giving three different spokes through $h$. Choose hits in the large source role on two spokes. Their sum gives a hit on the third and the three hits form a line $B$ avoiding $h$.

Sample an actual block over $B$ and a separate uniform actual centre over $h$. The first block has the common colour with probability at least $\gamma$. Condition on its selected data and on the private data of the centre. The three letters $Z_{p,h}$ at the hits have uniform joint law subject to sum $b_B(h)$, because $g_h$ is additive and the three base hits sum to zero. At each hit the other two letters use the independent centre slots $Y_h(p)$ and $Y_h(p+h)$ respectively. These six slots are distinct. One may even fix the other entries of the transversal before sampling the centre slots. Thus on the event that the three directed letters are heavy the conditional probability that the three spoke completions have this colour is at least $\theta^3$.

The third directed support has measure at least $\gamma-\theta$. Conditional on a value in it, the two large supports meet under the prescribed sum in measure at least $0.02$. We obtain a probability at least
$$
                     0.02\gamma(\gamma-\theta)\theta^3
$$
of a monochromatic sail. All input samples are counted with the original denominator $b^3$.

## 4. A common angle and two crosses

For violation (b) take $h$ with the role of the third point of the offending input pair. Denote the seven nonzero directions of the quotient by $i$. Choose a linear section of the quotient with representatives $p_i$. On the spoke through $h$ in direction $i$ use the order $p_i,p_i+h$ for the two leaves. Write $T_i$ for the corresponding difference support. Its measure is above $1/3-\delta$ independently of the order chosen.

For each quotient line $L=\{i,j,k\}$ take the three lifts
$$
             B_i=\{p_i,p_j+h,p_k+h\},\quad
             B_j=\{p_j,p_i+h,p_k+h\},\quad
             B_k=\{p_k,p_i+h,p_j+h\}.
$$
Every pair of lifts meets in one point. On $B_i,B_j$ this pivot is $p_k+h$. Denote their respective offsets at $h$ by $b_i,b_j$ for this paragraph. If the two blocks are of the required colour, we can test the two crosses at the pairs in directions $i$ and $j$.

Sample the actual pivot and one further point on each lift independently and uniformly, and complete both blocks. Condition on their selected data. The two cross differences in the chosen orders satisfy
$$
  T_i^{\rm value}-T_j^{\rm value}=b_i-b_j                          \tag{4}
$$
by subtracting (1), and the first is uniform. Indeed, given the slot at $h$ on the pivot, one free uniform slot remains on each side and the two are independent. The four directed letters at the two crosses are independent uniform conditional on these values and the selected data. For clarity write the leaves as $x,y$ on the first side and $u=x+h,v=y+h$ on the second, so the crosses are $x,u$ and $y,v$. The directed letters use $Y_x(u),Y_y(v),Y_u(x),Y_v(y)$. On the first side, $u,v$ are distinct indices external to this lift, with the pivot entries prescribed in the other lift. One free slot remains at each index, and the same holds on the other side. The private shifts in (2) are already fixed. None of these choices uses group $h$. The claim follows from the uniform input law and unique completion.

Consequently, conditional on the two selected profiles having the required colour, the probability of both cross completions having that colour is at least
$$
                   \theta^2 |(T_i-b_i)\cap(T_j-b_j)|_G .          \tag{5}
$$
Here and below the same letter $T$ for a support is distinguished from the observed value in (4). The two third points over $h$ may coincide. There are always four different blocks on six or seven points.

### Coupling three matched profiles

For one quotient line sample three independent uniform actual points over the three pairwise intersections of $B_i,B_j,B_k$. Use those points to complete each of the three blocks. Each pair of blocks has precisely the angle law above, since its two other inputs are independent of each other and of the pivot. Moreover the three matched colours are independent. Given the three private data, on each generating pair the colour reads only the two slots towards the other points on that line at each endpoint, with the private terms fixed. Distinct lifts have disjoint selected slot addresses at a common point, and the conditional colour frequencies are unchanged. Thus all three match the required colour with probability at least $\gamma^3$.

If each of the three angle tests has success probability less than $\delta\gamma^3\theta^2/3$, (5) and summation show that the expected sum of the three intersection measures, restricted to the event of three matched successes, is less than $\delta\gamma^3$. In this step the lower bound (5) is applied to each **two-block marginal** before restricting the nonnegative intersection measures to the three-success event. No independence of the cross tests given the third block is needed. There must therefore be fixed offsets $b_{L,i}$ for the three lifts with each intersection measure below $\delta$. These choices can be made separately on every quotient line if every angle test is small.

## 5. The seven simultaneous packing constraints

Suppose these offsets exist. For every one of the seven quotient lines $L$, its three translated sets $T_i-b_{L,i}$ have pairwise intersection measures below $\delta$ and each has measure above $1/3-\delta$. Thus
$$
       \mathbb E_{v\in G}
        \left|\sum_{i\in L}1_{T_i}(v+b_{L,i})-1\right|
                        \le 3\delta+6\delta=9\delta .             \tag{6}
$$
Indeed the mean deficiency from one is at most $3\delta$, and the positive excess is bounded by the sum of the three intersection measures.

Choose a spanning tree of the incidence graph of the seven directions and seven lines. This graph is connected, with 14 vertices and 21 edges. Translating each set independently and shifting the variable $v$ separately in each of (6) changes $b_{L,i}$ by the difference of two arbitrary vertex potentials. Choose potentials along the tree to set all 13 tree offsets to zero. All remaining offsets lie in the subgroup $H$ generated by at most eight elements. Its order is at most $m^8$ and prime to three.

On any coset of $H$, the sum over its points and the seven lines of the signed expressions inside (6) is
$$
                  3\sum_i |T_i\cap\text{coset}|-7|H|,
$$
using the translated sets after the tree normalization. This is a nonzero integer. Hence summing the seven mean absolute errors gives at least $1/|H|\ge m^{-8}$, contradicting $63\delta<m^{-8}$.

It follows that in every homogeneous four-space one of the ordered configuration tests succeeds with probability bounded below in terms of $m$ only. Each test has $b^3$ equiprobable inputs. There are $\Omega(M^4)$ such four-spaces, and the projections of a successful four-set span a three-space in each test. Each three-space belongs to $O(M)$ four-spaces. For a given projected configuration the choice of four-space and an ordering of its boundedly many roles bound the input multiplicity by a constant per four-space. Thus at least $\Omega_m(M^3 b^3)$ different monochromatic four-sets occur. This proves §1.

The proof needs the same observed support on a spoke in all quotient lines, with an order fixed by a linear section. The exponent restriction enters only in (6). The separate roles of the actual centre in §3 and the actual pivot in §4 are also essential.

