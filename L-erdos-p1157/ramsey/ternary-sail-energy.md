# The smallest sail count at the three-tag nonsail endpoint

[Local hand proof with independent finite checks, provisional. Independent review requested.] The energy problem is deterministic. Its application in §8 uses the separate random comparison, chart and stability arguments in [Pasch gluing](pasch-gluing.md) and [Pasch omissions](pasch-omissions.md). There are three physical tags, four possible values for the omitted label and three possible nonzero line sums. The three line sums are not colours of the original blocks.

## 1. Statement

Let $V$ be a finite binary vector space, $G=\mathbb F_2^2$. Suppose $g:V\to G$ satisfies
$$
             b(x,y)=g(x)+g(y)+g(x+y)\ne0\quad(x,y\in V).           \tag{1}
$$
This means its graph is sum-free. A function on nonzero points with nonzero sums on all lines extends by any nonzero value at zero. Then
$$
  \mathcal E(g)=\Pr_{x,u,v}
     [g(x)+g(x+u)+g(x+v)+g(x+u+v)=0]\ \ge\ 227/512 .              \tag{2}
$$
The three draws are independent uniform including zero. For dimension at least four the bound is sharp. Up to linear changes of the domain and codomain and addition of a linear map, all equality cases are the pullbacks under surjections onto $\mathbb F_2^4$ of
$$
 g_*(t)=
 \begin{cases}
 (1,Q(t))&t\ne0,\\
 (0,1)&t=0,
 \end{cases}
 \qquad Q(t)=t_1t_2+t_3t_4.                                      \tag{3}
$$
The transformations preserve (1) and (2). Near equality implies closeness to this family in normalized Hamming distance. Thus a quadratic example beats the $1/2$ energy floor for omissions in a fixed affine line avoiding zero, even allowing a linear shear of such omissions.

## 2. Fano planes and the test in dimension four

Colour each binary line by $b$ at any of its pairs. In a Fano plane the sum of the colours of the three lines through any fixed point is the sum of the seven values of $g$. If this is zero then every pencil has three distinct colours. Since every two lines intersect, this is impossible. Otherwise denote the sum by $a$. A pencil has colours $aaa$ or $abb$ for some $b\ne a$. Two different colours other than $a$ cannot occur in the plane because their lines intersect. In a nonmonochromatic plane the lines of the other colour have even degree at every point. If one occurs then each of its three points lies on another, giving at least four such lines. If their total number is $k$, each has three intersections with the other $k-1$ lines, at distinct points by even degree. Thus $k=4$ and the three $a$-lines are a pencil.

For a four-set complementary to a line, its sum of omitted values is the sum of the colours on the other two lines through any point of that line. Hence the number of zero-sum complements is seven in a monochromatic plane and three otherwise. Write $M$ for the fraction of monochromatic Fano planes in $V$. At dimension at least three, with the three arguments of (2) conditioned to be linearly independent the probability is
$$
                              R=(3+4M)/7.                          \tag{4}
$$
This is also the probability that two distinct lines through a uniform point, drawn uniformly without replacement, have the same colour. Indeed at point $h$ take the two lines determined with $x,y$. The four-set is $x,x+h,y,y+h$ and independence of $h,x,y$ makes their joint law the stated one. Equivalently a Fano plane contains 21 pairs of lines of which either 21 or 9 have equal colour.

On a subspace of size $D$ using at most two line colours, change the target basis so those colours have first coordinate one. The first coordinate of $g$ on the nonzero domain then equals one plus a linear map by (1) with that coordinate fixed. Remove the linear part. Let $s(x)$ be the sign of the second bit there, and for $h\ne0$ put
$$
 C_h=\sum_{x\ne0,h}s(x)s(x+h).
$$
The $(D-2)/2$ lines through $h$ have signs given by these pair products up to one common sign. Their sum is $C_h/2$, odd for $D\ge4$. Thus $C_h^2\ge4$ and
$$
       R=\tfrac12\left(1+
       \frac{\mathbb E_{h\ne0}C_h^2-2(D-2)}{(D-2)(D-4)}\right).    \tag{5}
$$
This is sampling two different lines. At $D=32$ we get $R\ge7/15$ and at least $11$ monochromatic planes out of 155 by (4) and integrality.

Call a four-dimensional subspace a **seed** if it uses at most two colours and has no monochromatic Fano plane. Then $D=16$ and $R=3/7$ force $C_h^2=4$ everywhere in (5). The seven products with sum $C_h/2=\pm1$ have product $-C_h/2$. This product is also $s(h)\prod_{x\ne0}s(x)$. Extend $s$ at zero by $\prod_{x\ne0}s(x)$. Its full autocorrelations now vanish at all nonzero shifts. For each binary linear functional $\lambda$ we obtain
$$
               \left(\sum_t s(t)(-1)^{\lambda(t)}\right)^2=16
$$
by expanding the square. Every affine hyperplane has sign sum $0$ or $\pm4$ by adding or subtracting the two corresponding sums and dividing by two. Thus the second bit extended by this sign has even parity on all three-dimensional affine flats. Its third differences vanish, including dependent steps by cancellation. Its multilinear polynomial has degree at most two since the coefficient of each monomial of degree at least three is the corresponding iterated coordinate difference at zero. The polar form is nonsingular, as a radical direction would give a constant nonzero-shift sign product. Remove the constant by adding the first bit when necessary, and the linear terms by a shear. A symplectic basis for the polar form now gives $(1,Q(t))$ on the nonzero points, after removing any new linear terms. This classification needs no assumption on $g(0)$.


## 3. A finite five-dimensional lemma

In dimension five with all three line colours, either there are at least six monochromatic Fano planes or there are none and precisely 16 of the 31 hyperplanes are seeds.

**Reduction.** Three colours imply some four-space already has all three colours. First choose two incident lines of different colours $a,b$. This is possible by connecting any two skew lines with a line meeting both. Call their intersection $p$. Take a line of colour $c$ different from both. If it contains $p$ we are done by spanning the three lines. Otherwise span it together with $p$. If some line of that plane through $p$ has colour $c$, use it with the original two. Otherwise the plane uses $c$ and one of $a,b$, and appending the original line of the other colour suffices. A three-space cannot use three colours by §2.

### 3.1 If there is a monochromatic plane

Write the dimension-five space as a three-space $W$ and three other cosets, where all lines of $W$ have colour $A$. Here $A,B,C$ denote the three nonzero letters locally. Subtract a linear map to make $g$ identically $A$ on $W\setminus\{0\}$. In any other coset two values cannot differ by $A$, since their indices sum to a nonzero element of $W$. Thus the values there are constant or take the form
$$
                        k_i+d_i f_i(t),\qquad t\in W,
$$
where $d_i\in\{B,C\}$ and $f_i$ is a nonconstant bit. Choose the three coset representatives to sum to zero. Each affine two-flat of a single value inside any one coset supplies a distinct new monochromatic Fano plane of colour $A$, by adjoining its direction space. Thus a constant coset suffices immediately. For the other cases put $k=k_1+k_2+k_3$. The cross-coset condition is
$$
        k+d_1 f_1(x)+d_2 f_2(y)+d_3 f_3(x+y)\ne0
                     \quad(x,y\in W).                            \tag{6a}
$$

If all $d_i=B$, then $k\in\{0,B\}$, since otherwise all lines would have colours $A,C$. Therefore $f_1(x)+f_2(y)+f_3(x+y)$ is constant. Setting one variable to zero and then subtracting the constant terms shows that all three functions have the same linear part and are affine. This supplies two flats in each coset, more than enough.

Otherwise arrange $d_1=d_2=B$, $d_3=C$. Let $S$ be the nonempty set of $z$ with $k+C f_3(z)\in\{0,B\}$. On it (6a) requires $f_1(x)+f_2(x+z)$ to be one fixed bit for all $x,z$. If $|S|=1$, its complement in $W$ contains seven affine two-flats. Otherwise $f_1,f_2$ are translates up to complementation with a common nonzero period, since every difference in $S$ is a period. Their level sets come from a four-point quotient by one period. A split of two against two there supplies two monochromatic affine two-flats in that coset and a split of one against three supplies three, by lifting each equal-colour pair. Also $S$ lies in a coset of the proper period subspace of $f_2$. If $|S|=4$ it is an affine two-flat itself. If smaller, its complement contains a two-flat since five points determine ten pairs with only seven nonzero possible sums. Two distinct pairs of the same sum are disjoint and give such a flat. Counting $W$ and the three cosets gives at least $1+2+2+1=6$ monochromatic planes.

### 3.2 The three-colour four-space

We need the following direct classification. In dimension four with all three line colours, the numbers of incident lines of each colour at a point have, up to order, the three types
$$
              (0,0,7)\text{ once},\quad(0,1,6)\text{ twice},
                    \quad(1,2,4)\text{ twelve times}.              \tag{6b}
$$
In fact the line-sum map is unique up to basis and colour changes.

First there is a point $p$ incident with all three colours. Otherwise the incident colour lists, of size at most two, intersect pairwise. If they have no common letter all three different two-element lists occur. Three points carrying these lists are noncollinear and their joins have three distinct colours, impossible in a Fano plane. If they have common letter $A$, choose a $B$-line and a $C$-line. They must be disjoint, and every join of their points has colour $A$. For $x,y$ on these two lines respectively the plane generated by the $B$-line and $y$ has the three $A$-lines through $y$ and four $B$-lines. Hence $x+y$ is incident with $B$. Exchanging the roles also gives $C$, and the join itself gives $A$, a contradiction.

The pencil at $p$ colours the seven points of the quotient by $\langle p\rangle$ with no rainbow line, by §2. Some colour is a singleton. Indeed the only other possible sizes are $2,2,3$. For the two pairs choose a member from each different from the sum of the opposite pair. Their sum lies in neither pair, impossible. Each pair of other points through the singleton has one colour, so the counts are $1,2,4$. Choose a basis $e,f,d$ of the quotient with $e$ of colour $A$, $f,e+f$ of colour $B$ and all four points outside their span of colour $C$. Choose lifts of the basis, also denoted by $e,f,d$. After a shear make $g(p)=g(e)=g(f)=g(d)=0$. Write $u_t=g(t)$ on their span, so $g(t+p)=u_t+b_t$ with $b_t$ the quotient colour for $t\ne0$.

On a quotient line with two colours $i,j$, the sum of its three $u$ values must lie in $\{i,j\}$. Indeed changing two lifts by $p$ gives increments $0,i+j$, and both sums must avoid zero. Changing the lift of $e$ and renormalizing toggles $u_{e+f}$ by $A+B$, and changing that of $f$ toggles $u_{f+d}$ by $B+C$ without affecting $u_{e+f}$. Arrange $u_{e+f}=B$, $u_{f+d}=C$. The value $u_{e+d}$ lies in $\{A,C\}$. Using the two pairs $(e,f+d)$ and $(e+f,d)$ gives $u_{e+f+d}\in\{0,B\}\cap\{0,A\}$, hence zero. Using $(f,e+d)$ now forces $u_{e+d}=C$. Thus there is at most one class.

For an explicit representative use $(t,h)\in\mathbb F_2^3\oplus\mathbb F_2$ with values $(1,1_{t=t_0})$ at $t\ne0$, for one fixed nonzero $t_0$, and $(0,1)$ at $(0,1)$. The lines through $(0,1)$ have the latter colour, and the others have second bit determined by whether their projected line contains $t_0$. Each projected line through $t$ has two lifts through a fixed point above $t$. This gives exactly (6b).

### 3.3 When no plane is monochromatic

Suppose all 31 hyperplanes of the five-space use three colours. Fix any point $p$ and let $i\le j\le k$ be its three incident colour counts among the 15 lines. Among the 15 hyperplanes through $p$ let $a,b,c$ count the three types in (6b) in the order displayed. A triple of differently coloured lines at $p$ spans a unique four-space by §2. A pair is in three four-spaces. Consequently
$$
 a+b+c=15,\qquad 8c=ijk,\qquad
 21a+15b+7c=3\left(\binom i2+\binom j2+\binom k2\right).
$$
If $ijk=0$ then $c=0$. Otherwise the positive sorted triples summing to 15 with product divisible by eight and at most 120 are
$$
 (1,2,12),(1,4,10),(1,6,8),(2,4,9),
 (2,5,8),(3,4,8),(4,4,7),(4,5,6).
$$
In all but the first the last equality requires $6a=3\sum\binom i2-225+ijk<0$. Thus $c\le3$ at every point. Summing over the 31 points contradicts the 12 occurrences per hyperplane in (6b). There is therefore a seed.

For any five-space containing a seed, the two alternatives proved directly in §4 below do not require the incidence bound there. Only the exceptional alternative can give zero monochromatic planes, by (5). In that case the map on nonzero points is a rank-four pullback of (3). The 16 hyperplanes complementary to its kernel point are seeds. Each of the 15 others contains lines of the kernel colour and both other colours by projection onto a Fano plane in the seed. This finishes the hand proof of the five-dimensional lemma.

### 3.4 Independent finite verification

The function on nonzero points can be normalized to vanish on a basis by subtracting a linear function. Identify indices by binary integers with basis vectors at powers of two. Omit the origin from all tests. At each new index $i$ exclude exactly the values $g(j)+g(i+j)$ for the pairs of earlier nonzero indices with sum $i$. These are all lines first completed at $i$. When $2^r<i<2^{r+1}$ it suffices to take $2^r\le j<i$, since exactly one of those two indices has the leading bit set.

[The integer checker](check_pasch_omissions.py) gives 6,771 normalized maps in dimension four. The 630 using three colours form a single orbit under basis additions followed by renormalization and the six linear target changes. It constructs that orbit from the representative with array (including a dummy zero at index zero)
$$
             (0,0,0,1,0,1,1,2,0,1,1,2,2,0,0,1).
$$
All operations preserve the problem, and extend to a fifth dimension. Normalize the fifth generator to zero and extend by the same test. For each of the 207 extensions the checker lists all distinct spans of independent triples, tests the seven lines in each and cross-checks the count by (4) using the pencils. The resulting histogram is

| Monochromatic planes | 0 | 6 | 7 | 8 | 12 | 16 | 24 | 32 | 64 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Extensions | 4 | 32 | 8 | 56 | 20 | 71 | 4 | 11 | 1 |

In each of the four cases with zero, the 31 hyperplane tests give 16 with two colours. This also checks the stated finite implication computationally. The table counts normalized extensions of a fixed restriction, without claims of uniform sampling from equivalence classes.

## 4. Finding a seed with many extensions

Assume $\dim V\ge5$. Call a five-space special if it has no monochromatic Fano plane. For a uniform five-space let $P$ denote the probability of being special and $T$ the probability of using at most two colours. These events are disjoint by (5). By §3 and the at-most-two-colour bound,
$$
                     155 M\ \ge\ 11T+6(1-P-T).                    \tag{6}
$$
In a five-space using at most two colours, at most 22 hyperplanes are seeds. Indeed each of the at least 11 monochromatic planes lies in three hyperplanes. Each of the three pairs of those hyperplanes determines that plane by intersection, and none of these hyperplanes can be seeds. Hence at least nine hyperplanes are excluded.

Fix a seed $U$. In coordinates of §2 on its nonzero points, write $V=U\oplus H$ and $g(t,h)=(X_h(t),Y_h(t))$. For each $h\ne0$, one of the following alternatives holds.

1. $X_h$ is constant. The five-space $U+\langle h\rangle$ has at most two line colours since the line sums all have first bit one.
2. There is one exceptional $s_h\in U$ at which $X_h$ differs from its common value $c_h$. For some $w_h\in\mathbb F_2$,
$$
       Y_h(t)=Q(t+s_h)+w_h\quad(t\ne s_h),\qquad
       Y_h(s_h)=1+w_h.                                           \tag{7}
$$
This five-space is special.

Indeed two indices $t,u$ with different first bit have $Y_h(t)+Y_h(u)=1+Q(t+u)$ by testing their sum in $U$. If both first bits occur at least twice, fix two indices in the smaller class. Comparing with the opposite class shows the latter lies in an affine hyperplane, since the nonzero derivative direction of $Q$ gives a nonconstant affine function. Both classes thus have size eight. Comparing with a third index of the smaller class now puts the larger class in two hyperplanes with independent normals, a contradiction. This proves the alternatives and (7).

In the second case translate the outer coset by $s_h$ by a linear change of basis and subtract the two constant bit shifts on it by a linear shear. On the nonzero domain we obtain (3) pulled back from $U$. A three-space projecting injectively has no monochromatic plane by the seed property. In any other three-space the kernel is a point, the lines through that point have colour $(0,1)$, and the remaining lines have first bit one. This proves specialness. In particular every five-space containing a seed is either special or uses at most two colours.

If no seed has more than half of its five-space extensions special, count incident pairs of seeds and five-spaces in two ways. Special spaces supply 16 per space, all other spaces supply at most 22 in the two-colour case and zero elsewhere. Therefore $16P\le22T$, which together with (6) gives
$$
      155 M\ge 88/19,\qquad
      R\ge r:=9187/20615.                                         \tag{8}
$$
Indeed $11T\ge(88/19)(P+T)$. With $z=1/|V|\le1/32$, independent draws in (2) contribute at least $r(1-z)(1-2z)(1-4z)$ from triples of full rank. Dependent directions $u,v$ always pass and give $3z-2z^2$ more. Thus
$$
 \mathcal E(g)-227/512\ge
 r-227/512+(3-7r)z+(14r-2-8r/32)z^2>0.                            \tag{9}
$$
The last quadratic has positive leading coefficient and negative discriminant. It gives an absolute positive gap. In the remaining case we have a seed for which the exceptional cosets of (7) span $H$, as they number more than half of $|H|-1$.


## 5. Aligning the exceptional cosets

Take the seed at the end of §4 and a basis of $H$ among its exceptional directions. For each basis element $e$, simultaneously translate the $U$ argument on its coset by $s_e$ and change its bit shifts by $(1+c_e,w_e)$. More explicitly use the linear maps on $H$ with those prescribed values on the basis, precompose in the domain by adding the first map to $t$, and then add the second map in the target. On the seed these changes do nothing. On each basis coset we now have exactly (3). All other cosets still obey one of the alternatives in §4.

Write $c_h$ for the modal first bit, including constant cosets, and put $c_0=1$. For a chosen basis direction $e$ and any $v\notin\{0,e\}$ we claim $c_v=c_{v+e}$. Otherwise the three modal first bits of $e,v,v+e$ sum to zero. At all choices $x,y,x+y$ in those three cosets away from their respective exceptions, (1) gives
$$
                      Q(x)+Y_v(y)+Y_{v+e}(x+y)=1.
$$
Fix nonzero $d\in U$. Compare at $(x,y)$ and $(x+d,y+d)$ for $x\notin\{0,d\}$. For any two such $x$ one can use a common $y$, since at most two values are lost in coset $v$ and at most one per $x$ in coset $v+e$. This forces $Q(x)+Q(x+d)$ constant on 14 points, impossible for a nonconstant affine function on 16. The claimed equality also holds at $0,e$ by normalization. Thus every coset has modal first bit one.

We now show that
$$
                 g(t,h)=(1,Q(t))\quad(t\ne0,\ h\in H).             \tag{10}
$$
This holds on the seed and on each chosen basis coset. Induct on the number of basis vectors in $h$, writing $h=v+e$ with $v\ne0$ already handled. Test $(0,e),(t,v),(t,h)$ for $t\ne0$ away from the possible exception of coset $h$. The first bits sum to zero and $g(0,e)=(0,1)$, so $Y_h(t)=Y_v(t)=Q(t)$. If the exception $s_h$ were nonzero, (7) would force a nonconstant derivative of $Q$ constant on 14 points. Thus there is no exception away from zero and (10) holds. This induction never accumulates an exceptional set.

The remaining function $a(h)=g(0,h)$ satisfies (1) on $H$ and takes only nonzero values, the latter by testing $(t,0),(t,h)$ with $t\ne0$. Conversely any such function gives a valid rule (10). A triple with precisely one zero $U$-coordinate contributes its nonzero value there, while three nonzero $U$-coordinates give first bit sum one.

## 6. The exact cost of the remaining function

Set $A=(1,0),B=(1,1),C=(0,1)$. Write $\alpha,\beta,\gamma$ for the probabilities of $A,B,C$ under $a$, and $\eta=\alpha+\beta$. Use three independent uniform points and their sum to compute (2), an invertible reparametrization of its draws. Conditioning on the projected $U$-coordinates gives the identity
$$
 4096\mathcal E(g)=1725+360\alpha+480\beta+
                  90(\alpha^2+\beta^2+\gamma^2)+\mathcal E(a).     \tag{11}
$$
Here are the counts. With exactly one zero among the four coordinates, the other three form a line. Its second bit sum is the polar pairing. At a fixed zero position the first of two ordered independent inputs has 15 choices and the second has six or eight choices for pairing zero or one, respectively. Multiply by four for the location of zero. With two zeros the other two coordinates agree, yielding $6\cdot15$ choices. The two $H$ arguments at those zeros are independent, since any three of the four arguments are independent. Four zeros give the last term. To count the first term temporarily fill the origin by $A$, making the first bit constant and the second bit $Q$. The parallelogram test passes on $16(16+15\cdot8)=2176$ triples by the polar pairing. Subtract $360+90+1$ to exclude every zero.

As $\mathcal E(a)\ge1-4\eta$ and $\gamma^2\ge1-2\eta$, (11) gives
$$
           4096\mathcal E(g)\ge1816+176\eta.                       \tag{12}
$$
The value $1816/4096=227/512$ occurs exactly for $a\equiv C$. Moreover the distance to (3) after the allowed transformations is $\eta/16$ for this choice of coordinates, at most $(16/11)(\mathcal E(g)-227/512)$. This linear bound applies whenever the gap in (9) is avoided. Conversely a modification on fraction $\delta$ changes (2) by at most $4\delta$.

## 7. Small dimensions

In dimension four use (4) with $R\ge3/7$ and the dependent-direction contribution in §4. This yields exactly $227/512$. Equality needs $M=0$ and zero contribution from pairs of independent directions whose affine plane contains the origin. The latter says no line has colour $g(0)$. Thus the whole four-space is a seed with $g(0)$ the third colour, yielding (3). In dimension three the same bound gives $31/64$. In dimensions at most two the dependent-direction probability alone is at least $5/8$. This completes the proof.

## 8. Transfer back to the marked blocks

For $m=3$ in the random extensions of [Pasch omissions](pasch-omissions.md), impose $\Delta\ge7/27-o(1)$ and $o(N^3)$ marked nonsail seven-point sets. Then with high probability every such marking has at least
$$
                \left(\frac{8+7(227/512)}{6\cdot3^7}-o(1)\right)N^3
                                                                    \tag{13}
$$
unordered marked sails. This is sharp by taking the missing labels from a rank-four quotient as in (3) and selecting the actual transversal triples of label sum zero. Indeed $q=4$ and $q^3-7q^2+21q-28=8$ in Pasch omissions (5). The original mark can be adaptive. If (13) is attained up to $o(N^3)$, §§4–7 give that after linear changes and a shear the omitted labels agree with a rank-four example at all but $o(n)$ base points. Translate the injections on those points to match the model exactly. Only $o(N^2)$ further actual blocks change. All per-point bijections onto the three available labels are allowed.

This is a simultaneous endpoint tradeoff. It does not impose a sail lower bound of this size when the nonsail hypothesis or the density hypothesis is dropped. It gives no unrestricted BES conclusion. The [finite checker](check_pasch_omissions.py) also checks (6) of Pasch omissions for all 2,880 admissible Fano assignments, (11)–(12) for 1,596 inner functions of orders $1,2,4,8$, the exact discriminant in (9), and the quadratic pullbacks through order 256. The proofs above do not require the computer checks.
