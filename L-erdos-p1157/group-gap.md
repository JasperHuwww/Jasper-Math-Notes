# A uniform strict half gap in finite group tables

[PROOF, provisional hand proof for independent audit] This combines the two-colour argument of [group colours](group-colours.md) with the operator argument of [matrix flips](matrix-flips.md) and [averaged flips](ramsey/averaged-flips.md). The last note supplies the large-degree step. The proof uses all three pivot conventions. It has no bounded-order, solvability or nilpotency assumption on the input group.

**Update.** [Missing pivots](missing-pivots.md) extends the half gap to charts with an arbitrary ambient size, requiring only one injective axis. [Metric compression](metric-compression.md) allows a fixed small error in a bi-invariant metric and one separated axis.

## 1. Statement

There are absolute $\varepsilon,c>0$ such that in the multiplication table of **any** sufficiently large finite group $L$ of order $n$, any family of at least $(1/2-\varepsilon)n^2$ cells has at least $cn^3$ unordered four-sets spanning at most seven points of the three separate parts. The conclusion survives separate relabellings of the parts. A four-set with only six points is counted. No assertion is made for a specified pivot, arbitrary positive density or arbitrary Latin tables.

Suppose otherwise. Along a sequence with unbounded order take marks of density at least $1/2-o(1)$ and count $o(n^3)$. In each convention [matrix flips §1](matrix-flips.md) applies. In particular all three shadow signs have scalar operator norm $o(1)$, since their normalized fourth moments are bounded by four times their cut norm by freezing the two arguments at the opposite corner.

## 2. Checking the dimension split

Take any irreducible unitary representation $\pi$ of $L$, of dimension $d_\pi$. Use the kernel $T(y,u)=\pi(uy)$ from row fields to column fields, $D(y,u)=f(u,y) T(y,u)$ with $f=2F-1$, and $R=(T+D)/2$. The transport on $uy=xv=s$ is exact since $xy=s(uv)^{-1}s$. We claim $\|D\|=o(1)$ uniformly in $\pi$. Along any subsequence with bounded dimension this is exactly [matrix flips (3)](matrix-flips.md), in the transposed convention.

For clarity here is an independent check of the short large-degree input [averaged flips (1)–(2)](ramsey/averaged-flips.md). At each $s$ let $M_s$ be the matching supported on marked cells of this letter, taking the field at the matched row to the column by $\pi(s)$, and zero on unused columns. A matching uses no $1/n$ factor. Put $H_s=M_s M_s^*$, multiplication by the active column indicator. Then $\mathbb E_s M_s=R$. For $J=T,D$,
$$
       \mathbb E_s H_s J M_s^*=\tfrac12 J R^*+o_{\rm op}(1).       \tag{1}
$$
Indeed at each input row $u$ the vector-valued function $y\mapsto J(y,u)^*a(y)$ is independent of $s$ and has squared mean one for a unit field $a$. The column-letter cut gives $\mathbb E_s\|J^*(H_s-1/2)a\|^2=o(1)$ by applying the scalar operator norm coordinatewise. Pair with $M_s^*b$ and use Cauchy. Only one direction depending on $s$ is needed here, in contrast to the stronger trace transport estimate.

The left side of (1) is self-adjoint for $J=T$ by the transport, and skew-adjoint up to $o_{\rm op}(1)$ for $J=D$ by the active sign flip. Indeed on a pair of active columns the blocks are the cross matrices times $\pi(s)^*$ on the right. The average error has scalar majorant at most two with vanishing mean, hence vanishing operator norm by the scalar Hilbert–Schmidt estimate. Thus $TR^*$ is almost self-adjoint and $DR^*$ almost skew-adjoint. Their sum is self-adjoint so $DR^*=o_{\rm op}(1)$, giving
$$
          \|D\|^2\le\|D\|\|T\|+o(1).
$$
By Schur orthogonality $\|T\|\le1/d_\pi$. More explicitly, averaging the squared norm of $\mathbb E_u\pi(u)\pi(y)h(u)$ over $y$ gives
$d_\pi^{-1}\sum_{ijk}|\mathbb E_u\pi_{ij}(u)h_k(u)|^2\le d_\pi^{-2}\|h\|_2^2$. This proves the claim on the remaining subsequences.

The full matching pullback is $h(x)\mapsto h(x^{-1}s)$, namely right translation on functions followed by inversion on the output. Decompose the common fibre for the right regular representation, prior to the inversion. The maximum over the orthogonal summands bounds the entire signed operator. This proves [matrix flips (6)](matrix-flips.md) on every finite group sequence here. No large multiplicity cost occurs.

## 3. Complement and contradiction

In each orientation the probability of four marked cells differs by $o(1)$ from the probability of four unmarked cells. Indeed use the linear and cubic expansion in [matrix flips §3](matrix-flips.md). The two tests paired against the signed operator for the hard cubic are the original signs at the two crosses. The matched pair can be interchanged. The other cubics require only an ordinary cut. Switching orientation changes the table by coordinate permutations and inversions since we may write $xyz=1$. Thus both colours would have subcubic count in all three orientations. This contradicts [group colours §§1–6](group-colours.md). To pass between conventions, a four-set on at most seven vertices has at least two vertices on each axis by linearity, with two axes of size two. It is the entire rectangle on those axes with at least one pair of equal opposite entries. Repetitions cost $O(n^2)$ and the number of ordered descriptions of any four-set is bounded absolutely.

The two uses of representation theory are separate. In §2 large degrees are harmless by averaging before taking the norm. In the two-colour proof the equality cases at degrees two and three require an additional argument on normal subgroups. The external inputs on the final quotient are as in [group colours §6](group-colours.md) and [round 4 groups](audits/codex/round4-groups.md). This is an existence result for the constants.

## 4. Balanced three-class crossings

Here is a separate reduction useful for single-set systems. Label each of $X,Y,Z=L$ by classes in $\mathbb F_3$, with functions $a(x),b(y),c(z)$ respectively, each class having fraction $1/3+o(1)$ on its own axis. Use $xy=z$. Suppose the retained group triples have pairwise distinct classes and, on each pair of axes and each ordered pair of different classes, the retained shadow differs from $1/2$ by $o(1)$ in cut norm with full denominator. Then for some nontrivial homomorphism $\ell:L\to\mathbb F_3$ and constants $a_0+b_0+c_0=0$ we have, up to $o(n)$ exceptions in each part,
$$
 a(x)=a_0+\ell(x),\qquad b(y)=b_0+\ell(y),\qquad
                  c(z)=c_0-\ell(z).                              \tag{2}
$$
In particular such a crossing has $\Omega(n^3)$ four-sets by §1.

To see the last implication choose any three distinct classes. The corresponding exact cosets in (2) give a complete Latin subsquare of relative order $1/3$, isotopic to the table of $\ker\ell$. For example write its rows $x_0 h$ and columns $k y_0$. The output is $x_0 h k y_0$. The cut on those two classes and the $o(n)$ errors give density $1/2+o(1)$ on this subsquare, as required.

For (2), a fixed ordered triple of distinct classes gives ambient equation probability at least $1/18-o(1)$ by the retained cut, whereas the product of the three class densities is $1/27+o(1)$. There is consequently a nontrivial irreducible unitary representation $\pi$ for which the conditional matrix mean on the third class has norm bounded below. Indeed the kernel $h(xy)$ for the third indicator centred by its mean has large operator norm against the other two indicators by this excess. After inverting the input it is convolution, whose norm is the maximum norm of its Fourier matrices by the regular representation decomposition. By Schur orthogonality the norm for a degree-$d$ representation is at most $\|h\|_2/\sqrt d$, so $d$ is bounded. Pass to limits of the finitely many conditional matrices
$$
 A_i=\mathbb E[\pi(x)\mid a=i],\quad B_j=\mathbb E[\pi(y)\mid b=j],
 \quad C_k=\mathbb E[\pi(z)\mid c=k].
$$
Use the same notation for their limits. Each list sums to zero. On distinct classes the cuts imply
$$
                  A_i B_j=C_k,\quad C_k B_j^*=A_i,\quad
                       A_i^* C_k=B_j .                            \tag{3}
$$
For example sum the matrix $\pi(z)$ on the retained triples of these classes first on the $X,Y$ projection using the product of the two matrices, then on $X,Z$ using only $\pi(z)$. Each count fixes the remaining class by distinctness. Each normalized scalar mass is $1/18+o(1)$ and the entry expansions are finite. The other equations follow by using $\pi(x)$ and $\pi(y)$. Summing over the other two values with one index fixed extends each identity to **every** $i+j+k=0$, including the equal triple, using the zero sums.

Take $\omega=\exp(2\pi i/3)$ and one of the two nonzero frequencies $t$ for which $C=3^{-1}\sum_k\omega^{-tk} C_k\ne0$. Let $A,B$ use weights $\omega^{ti},\omega^{tj}$ respectively. Averaging (3) gives $AB=C,\ CB^*=A$. Thus $A B B^*=A\ne0$ and $\|B\|=1$ since $B$ is a contraction. By the same argument $\|A\|=1$. The Schur bound for the unit-modulus test $\omega^{tb(y)}$ implies $d=1$. Now all three scalar Fourier means have modulus one in the limit. The functions $\omega^{ta(x)}\pi(x),\omega^{tb(y)}\pi(y),\omega^{-tc(z)}\pi(z)$ are close to constants of modulus one in mean square. Cubing the first implies $\pi^3$ is trivial eventually by character orthogonality, so the constants can also be taken among third roots. The original character is nontrivial and $AB=C$ gives the required sum of constants. Writing $\pi=\omega^{-t\ell}$ proves (2). The proof gives the sequential statement by extracting a subsequence of any alleged failures of approximation.

## 5. A fixed Steiner base

Take [sparse fibres §§1,2,4](ramsey/sparse-fibres.md) with a fixed Steiner triple system on $v$ vertices, equal fibres of order $m\to\infty$, arbitrary internal linear triples and arbitrary partial Latin tables above the blocks. At a fixed base point $o$ let $d$ be the dimension of the ternary functions on the base that vanish at $o$ and have zero sum on each block. Choose $\max(1,d)$ blocks so each nonzero such function is nonconstant on at least one of them. For $d>0$ take the blocks through $o$ and points giving a basis of evaluations. For $d=0$ use any block.

If the prescribed tables are subfamilies of group tables up to isotopy, allowing unrelated groups, then there are $c_v,\epsilon_v>0$ such that at linear density at least $1/3-\epsilon_v$ the count is at least $c_v(vm)^3$. Indeed otherwise [half cap §6](half-cap.md) gives three asymptotically balanced classes with all but $o(m^2)$ edges rainbow and half cuts between different classes. The fibre proportion vectors on any block satisfy [sparse fibres (1)](ramsey/sparse-fibres.md), by counting a retained rainbow triple on the three pairs, since each pair of different base points determines its block. Thus either all fibres are pure or all are uniformly split. In the pure case the labels give a nonconstant ternary form after subtracting the label at $o$. A prescribed block is then rainbow of density $1/2+o(1)$, impossible by §1. In the uniform case apply §4 on one prescribed block. This proves the assertion. It suffices that one prescribed block admits the balanced lemma and all prescribed blocks have the tripartite gap. The conclusion depends on the fixed base size.
