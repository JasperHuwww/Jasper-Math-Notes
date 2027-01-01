# Arbitrary offsets for the extremal rank-four field construction

[Local proof modulo the indicated finite certificate. Provisional, independent review requested.] Work in the finite problem of [four-palette §8](four-palette.md). This note does not assume that one colour has asymptotically minimal density.

## 1. Statement

Put $G=\mathbb F_4=\mathbb F_2[u]/(u^2+u+1)$ and identify $0,1,u,1+u$ with the binary numbers $0,1,2,3$ respectively. Write $V=E\oplus K$ where $E=\mathbb F_2^4$, $|K|=q$. Use the multiplier
$$
   g(t,k)=\begin{cases}
     1+u Q(t)&t\ne0,\\
     u&t=0,
   \end{cases}
   \qquad Q(t)=t_1t_2+t_3t_4.                                   \tag{1}
$$
Consider the four omission functions $f+c g$ for $c\in G$, where $f:V\setminus\{0\}\to G$ is **arbitrary**. Every line sum of $g$ is nonzero. For each three-space $W$ and each omission function, count the linear maps $W\to G$ avoiding it on all seven nonzero points. Write $S$ for the sum over the four colours as in four-palette §5.

**Result.** At every $q$, the mean of $S$ over three-spaces is minimized exactly by
$$
                         f=c_0 g+L                              \tag{2}
$$
for a constant $c_0\in G$ and a binary linear map $L:V\to G$. Near minimizers have normalized Hamming distance $O(\epsilon)$ from (2) for additive score excess $\epsilon$. The minimum is $33+12(p_0+p_1)$, where $p_i$ is the probability that a uniform three-space projects to dimension $i$ in $E$. In particular the sharp limiting score for this matrix function, allowing all offsets, is $17055/512$.

This concerns $B(t,k)$ equal to multiplication by (1), including changes of coordinates, colour renaming and addition to $B$ of a linear matrix-valued function, which contribute no new line sums. It leaves the general choice of $B$ in four-palette (7) open.

## 2. Three-space statistics

Call the dimension of the projection of a subspace to $E$ its rank in this note. With $D=(16q-1)(16q-2)(16q-4)$,
$$
 (p_0,p_1,p_2,p_3)=
 \frac1D\big((q-1)(q-2)(q-4),\ 105q(q-1)(q-2),\
                 1470q^2(q-1),\ 2520q^3\big).                    \tag{3}
$$
Count ordered independent triples by the rank of their three projections. For a fixed projection map of rank $i$, its kernel of dimension $3-i$ must lift injectively into $K$, and each complementary basis vector has $q$ choices. There are $1,105,1470,2520$ projection maps of ranks zero through three, respectively.

For a three-space put $A=S-33$. For each of its seven lines $L$ write $b_L=\sum_{x\in L}g(x)$, $a_L=\sum_{x\in L}f(x)$ and $\chi(L)=a_L/b_L$. The indicator $J$ in four-palette §7 is one exactly when $\chi$ is constant on these seven lines. In ranks zero and one all $b_L=u$. In rank two the three lines through the kernel point have $b_L=u$ and the remaining four have the other fixed value $1$ or $1+u$ according to the polar pairing in the image. In rank three the restriction of the polar form has rank two, giving three lines of one colour and four of another. These descriptions also show that (2) has $A=12$ in ranks zero and one, and $A=0$ otherwise.

In ranks zero and one put $d=12-A$, the saving relative to (2). Let $d_i$ be its rank-conditional mean. In ranks two and three let $a_i$ be the conditional mean of $A$, which is nonnegative. Put all conditional means for absent ranks equal to zero. On rank-two spaces use the integer weight
$$
 w=\begin{cases}
 0&J=1,\\
 3&J=0,\ A=0,\\
 4&A=1\text{ or }2,\\
 7&A=7 .
 \end{cases}                                                     \tag{4}
$$
These are the only cases by the score table or the finite check below. Write $\bar w$ for its conditional mean at rank two.

Uniform incidences of subspaces of specified dimensions and ranks below yield uniform marginals of each specified type. This follows by choosing bases first in $K$, then in the projection, and using linear shears from $E$ into $K$ to match the lifts. This sampling statement does not require the polar form to be invariant under all such maps. In rank two both polar types are checked.

## 3. Paying for the low ranks

First
$$
                       d_0\le \tfrac73 d_1                         \tag{5}
$$
when rank zero occurs. In a rank-one four-space the kernel is the single rank-zero plane $W$. On all fifteen planes the line multiplier is constant. The line offsets on $W$ are affine in the nonzero normals of $W$. For a constant offset we need no bound. If the linear part has rank one the two frequencies are three and four, and the saving is nine. If it has rank two the frequencies are one, two, two, two and the saving is twelve. These savings follow from the single-colour score table of four-palette §5 summed over the four constant shifts.

Any other planes in this four-space with constant line offset must all have the same value since they meet pairwise in a line. Each line in $W$ is the intersection with exactly two other planes. Consequently in the first case at least six of the other fourteen planes have nonconstant offsets, and in the second case at least ten. Each such plane saves at least nine. Thus the original saving is at most $7/3$ times the average saving on the other planes. Average the incidences to obtain (5).

For any rank-two four-space, with three planes of rank one and twelve of rank two, the first finite inequality is
$$
              \sum_{\mathrm{rank}\ 1} d
                      \le \sum_{\mathrm{rank}\ 2}w .              \tag{6}
$$
The rank-two check of [check_field_offsets.cpp](check_field_offsets.cpp) tests both a totally isotropic image and an image of polar rank two. In the first case take the form on the image to be zero and in the second case $t_1t_2$, after discarding its linear part. The linear part does not change $b_L$ on any line, including those with deficient projection. There are $4^{11}$ offsets after fixing the four basis values to zero. All pass (6) for each image type. The check finds 192 cases per type attaining the full saving of 36 at zero total cost on the twelve rank-two planes. Thus an inequality using only $A$ instead of the weight cannot hold with any fixed multiplier here. Averaging (6) gives
$$
                           d_1\le 4\bar w.                         \tag{7}
$$
If rank one is absent, use $d_1=0$.


## 4. A single derivative on fifteen positions

The key estimate, when $q\ge2$, is
$$
                     14 a_2 +24 a_3\ \ge\ (21/5)\bar w .           \tag{8}
$$
In a rank-three four-space $U$ write
$$
        R(U)=5\left(2\sum_{\mathrm{rank}\ 2} A+
                    3\sum_{\mathrm{rank}\ 3} A\right)
                    -3\sum_{\mathrm{rank}\ 2} w .                 \tag{9}
$$
There are seven planes of rank two and eight of rank three. The minimum of (9) is $-42$, so it is important to use more than one $U$.

Take a uniform nonzero $h\in K$ and an independent uniform linear section $\sigma:E\to V$ of the projection. For $t\in E^*$ put
$$
               F(t)=f(\sigma(t))+f(\sigma(t)+h)+f(h).              \tag{10}
$$
For each hyperplane $T$ in $E$ consider $U_T=\sigma(T)+\langle h\rangle$. These spaces have a common kernel and a common function (10). If $T$ is uniform then $U_T$ is uniform among rank-three four-spaces. Given $h,T$, the restrictions of the linear shifts of $\sigma$ induce all maps to $K/\langle h\rangle$ on $T$ equally often.

Every $T$ has a basis consisting of a symplectic pair followed by the nonzero radical point for the polar form. In those coordinates $Q|_T$ differs from $t_1t_2$ by a linear function. On the abstract four-space with indices $t+8i$ for $t\in\{0,\ldots,7\}$ and $i\in\{0,1\}$, use $8$ for $h$. For each of the $4^7$ lists $F|_T$ let $\psi(F|_T)$ be the minimum of (9) over all offsets with that list, testing the multiplier $1+u t_1t_2$ for $t\ne0$ and $u$ at $t=0$. All choices of the above basis give the same minimum by transporting the offset and ignoring linear parts of the multiplier. Changing the section within $U_T$ swaps some pairs in (10), leaving each sum unchanged. The restriction of the actual offset qualifies. Thus
$$
                 \sum_T R(U_T)\ \ge\ \sum_T\psi(F|_T)\ \ge\ 0.      \tag{11}
$$
Here the second inequality uses the following finite verification.

* Enumerating $4^{11}$ offsets in the rank-three four-space after removing a linear term gives all $4^7$ lists. Exactly 192 lists have negative minimum.
* If one restriction has negative minimum, move that hyperplane to $\langle e_1,e_2,e_3\rangle$ by a symplectic transformation of $E$. Such transformations act transitively since they act transitively on the nonzero radical points, and the basis invariance just proved preserves the other minima as well. If none is negative the inequality is immediate.
* Test each of the 192 lists with all $4^8$ extensions to the other points of $E^*$. For each hyperplane, the checker uses its radical and the first available symplectic pair in it. The minimum sum in these 12,582,912 tests is 52. This proves (11). The offsets attaining the individual minima are not required to agree across the hyperplanes. The retained seven-entry lists must come from the same fifteen-entry list.

Averaging (11) gives $5(14a_2+24a_3)\ge21\bar w$ as claimed.

## 5. Conclusion and stability

Let $H=p_2a_2+p_3a_3$ and $L=p_0d_0+p_1d_1$. For $q\ge4$, (3) gives $p_0\le p_1/105$, $p_2\ge14p_1$, $p_3\ge24p_1$. Consequently
$$
 L\le(46/45)p_1d_1\le(184/45)p_1\bar w
            \le (184/189) H .                                    \tag{12}
$$
This remains true for $q=1,2$ since $L=0$. The score excess over (2) is $H-L\ge(5/189)H$. This proves minimality for arbitrary offsets, without keeping any colour size or frequency fixed. Taking $q\to\infty$ in (3) gives the limit in §1.

For rigidity the same checker shows that in rank-three or rank-four four-spaces zero total $A$ implies $J=1$ on every plane. There are four normalized offsets with zero total cost for each rank. In rank four any symplectic basis puts the restricted form in the coordinates of (1) up to a linear term. In particular on a random rank-four four-space we get a nonconstant $\chi$ on a constituent plane with probability at most $15 a_3$ by the union bound. Hence in rank three the probability of $J=0$ is at most $15a_3$. In rank two it is at most $\bar w/3$ by (4). In the low ranks $d\ge9$ whenever $J=0$. By (3), (8) and (12) the total failure probability for $J$ is $O(H)$ with an absolute constant, using $p_2/p_3\le14/24$. For $q=1$ there is no rank two.

Two distinct incident lines are in a unique plane. Thus their $\chi$ values disagree with probability $O(H)$ for a uniform incident pair. For a uniform pair of skew lines join one uniform point from each by a third line. The two adjacent pairs have the uniform incident law by symmetry, so the same estimate holds. Independent uniform lines now give a modal value $c_0$ with failure $O(H)$. Extending $f+c_0g$ at zero by zero gives additivity error $O(H)$, also accounting for dependent pairs. The elementary mode repair in [Pasch omissions §2](pasch-omissions.md) yields the claimed distance for small $H$. For larger $H$ a trivial bound suffices. With $H=0$ the equations already hold everywhere, giving (2) exactly. Conversely point edits on a fraction $\delta$ affect at most $7\delta$ of the planes, with bounded score per plane.

## 6. Computation boundary

The checker uses binary integer coordinates, summing via exclusive-or. For each of the fifteen planes of an abstract four-space it obtains the offset and multiplier as affine functions on the normals by evaluating at zero and the three basis normals. The value at zero is the sum of all seven point values. For each colour it computes both the zero-line count and the number of nonzero normals with the same value as at zero. The seven-entry score table is from four-palette §5. The enumeration splits the two bits of the offset into independent eleven-bit lists. The coverage of the enumeration, coordinate reductions, averaging and asymptotic transfer are hand arguments. No Lean certificate is claimed.

