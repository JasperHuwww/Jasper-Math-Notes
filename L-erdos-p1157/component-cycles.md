# Relative cycles with several letter components

[PROOF, provisional hand proof] Unlike the composition argument across axes, **one odd board suffices** here. Take a Latin table of order $m$ and an odd signing on $YZ$ at the $X$ matchings. Let $c$ be the number of components on $X$ in [composition directions §1](composition-directions.md). The components use just the unsigned table. Let $a,b$ be different $X$ labels, in components of sizes $s,t$ respectively. For the even-cycle conclusions assume that their relative cycles are even, automatic with a second odd board in either other orientation, by [odd matching cycles §3](odd-matching-cycles.md).

## 1. The angular bound

Write $M_x$ for the signed matchings and $U$ for the $c$-space of vectors constant on components. By (1) of composition directions each $M_u$ for $u\in U$ polarizes against all matchings. Normalize $M_b$ to the identity by a common right multiplication by $M_b^\top$. Keep the notation for the normalized matrices. Put $D=M_a$, $C=(D+D^\top)/2$.

Every $M_u$ preserves every real eigenspace $E_\gamma$ of $C$. Indeed set $J_u=M_u-u_b I$, $B=(D-D^\top)/2$. The $J_u$ are skew and
$$
     J_u D^\top-DJ_u=2u_a I-2u_b C,\qquad
     D^\top J_u-J_u D=2u_a I-2u_b C .
$$
These are the two transpose versions of the same polarization. Their difference gives $[C,J_u]=0$. The restrictions to $E_\gamma$ of the matrices indexed by $U$, followed by $D,I$, form a linear norm composition with scalar Gram
$$
 \begin{pmatrix}
 I_c & p_a & p_b\\
 p_a^\top&1&\gamma\\
 p_b^\top&\gamma&1
 \end{pmatrix},                                                   \tag{1}
$$
where $p_i$ is the projection of the letter vector onto $U$, in an orthonormal basis. In other words the transpose times the matrix of any linear combination is the scalar quadratic form times the identity, by polarization. In particular (1) is positive semidefinite. Its rank is $c$ plus the rank of the residual block
$$
  \begin{pmatrix}1-1/s & \gamma-\langle p_a,p_b\rangle\\
         \gamma-\langle p_a,p_b\rangle &1-1/t\end{pmatrix}.         \tag{2}
$$

Every relative cycle of length $l$ contributes $\gamma=-\cos(\pi/l)$ by the cycle sign in [odd matching cycles §1](odd-matching-cycles.md). Consequently
$$
 \cos(\pi/l)\le
 \begin{cases}
 1-2/s & a,b\text{ in the same component},\\
 \sqrt{(1-1/s)(1-1/t)} & \text{otherwise}.
 \end{cases}                                                      \tag{3}
$$
In the second line the omitted projection inner product is zero. In the first it equals $1/s$. The bound on a component uses its own size, independently of the ambient order.

In particular a component of size two is impossible. Indeed (3) makes every cycle comparing either member to **any** other letter a transposition, using strict inequality with $\cos(\pi/4)$ in the second line and evenness. Such a label is isolated in the graph except for loops. To see the equivalence, reflect any one of its entries across any other matching. The reflected entry has the same label exactly when the corresponding relative cycle has length two. More generally if all lengths are $2\bmod 4$, sizes two through four are impossible by strict inequality with $\cos(\pi/6)$.

## 2. Multiplicity

A scalar Gram of rank $d$ on a nonzero space of dimension $h$ yields $d-1$ anticommuting skew orthogonal matrices there. Diagonalize the Gram, use linear combinations giving $d$ orthonormal directions, and normalize the first matrix to the identity. For $d\ge5$ we have $8\mid h$. Indeed the product of the first three skew generators is a symmetric involution commuting with them. On each eigenspace the first two generators split off orthogonal four-spaces spanned by $v,A_1 v,A_2 v,A_1 A_2 v$ for any unit vector $v$, and the fourth generator exchanges the eigenspaces.

Assume $a,b$ are both nonsingleton and all their cycle lengths are even. For any even $l$ take $\gamma=-\cos(\pi/l)$. Its eigenspace has dimension twice the sum of the multiplicities of lengths $jl$ with $j$ odd. This follows by raising either of the two eigenvalues $-\exp(\pm\mathrm i\pi/l)$ to each even length, since each cycle product is $-1$. Apply (1) and descend in length.

* If $c\ge4$, every length has multiplicity divisible by four. Indeed (2) has positive diagonal so $d\ge5$.
* If $c=3$ this conclusion still holds for a pair in the same nonsingleton component. The only possible rank loss would have $\cos(\pi/l)=1-2/s$. A rational $2\cos(\pi/l)$ is an integer by the elementary recurrence in [odd matching cycles §2](odd-matching-cycles.md). For even $l$ this leaves only $l=2,s=2$, already excluded under the all-pairs evenness assumption. For this bullet assume evenness for the entire table.
* For $c=3$ in different nonsingleton components, possible exceptions are $l=4$ with $\{s,t\}=\{3,4\}$ and $l=6$ with $\{s,t\}$ equal to $\{5,16\},\{6,10\},\{7,8\}$. Here too assume all pairs even. Indeed equality in (3) makes $2\cos(2\pi/l)$ an integer. The cases $l=2,4,6$ give respectively impossibility, $(s-2)(t-2)=2$, and $(s-4)(t-4)=12$. A loss at length six could affect length two in descending order, so the precise unconditional conclusion in the exceptional size cases is divisibility by four of the **sum** over odd multiples of each nonexceptional length.

Thus with two independent odd boards, for either tested graph either all components are singletons or $c\ge3$ implies $8\mid m$, by taking a pair in one nonsingleton component. If all are singletons the elementary translation argument bounds $m\le8$.

## 3. Application to the star example without a classification

Consider the concrete order-sixteen table in [star factorization (4)](star-factorization.md), including the diagonal as label zero. The $X$ graph on matching labels has at least four components. Labels $0$ and $B_0$ are singleton since both permutations commute with every mate. The other $A$ and $B$ labels cannot meet since the parity of changing half survives reflection across any matching. The two vertex directions already have odd boards. A third, even one chosen independently, would give multiplicity divisible by four for every relative length between nonsingleton labels.

In fact the pair $A_1,B_1$ has two six-cycles and two transpositions. On the first coordinate its relative permutation is the product of $x\mapsto x+1$ and $x\mapsto\alpha^{-1}(\alpha(x)+1)$. The second coordinate flips. A direct substitution of the eight values gives the asserted lengths. In particular neither label is singleton. This contradiction excludes a third odd board on the explicit example. No enumeration of other Latin squares or of Hadamard matrices is involved.

## 4. A small-component condition

If all pairs within a component of size $s$ have only transpositions, normalize one of its matching permutations to the identity. The other unsigned permutations in the component are commuting involutions, so all their orbits have power-of-two sizes. On each orbit of size $h$ the $s$ signed permutation restrictions have scalar Gram $I_s$, by oddness on the intercalates. In detail the off-diagonal entries of a product with the transpose pair off with their negatives exactly on the transpositions. Thus $s\le h$ and $2^{\lfloor(s-1)/2\rfloor}\mid h$ by [composition directions §2](composition-directions.md). Also $8\mid h$ for $s\ge5$ by §2 here. All these divisibilities pass to $m$ by summation.

For a pair of common boards the tested graphs have only lengths $2\bmod4$, and (3) forces transpositions within any component of size at most fourteen, since $1-2/14<\cos(\pi/6)$. Thus any nonsingleton component there has size at least five, and if $8\nmid m$ it has size at least fifteen. The conclusions for two independent boards only use evenness, giving the transposition condition within components of size at most six.
