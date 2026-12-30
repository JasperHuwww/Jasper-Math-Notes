# Commuting actions of the selected labels and a density increment

[JOINT CONSEQUENCE, provisional hand proof] The inputs are p1157 [rectangle residuals (3),(10)](../rectangle-residuals.md), [angular rectangles §§2–3](../angular-rectangles.md), and the block restriction in [band quotient §§4–6](../band-quotient.md). Here the compact kernel comes from a separated residual of the **input** sign. We show that two-label swaps force commuting isometries on its fixed singular spaces. This gives a density increment for a square of labels with negligible unsigned reversal count if the full spectral law on ordinary rectangles fails. A separate application gives a transport law on the two synchronized positions. No density increment for the original edge set is asserted.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md), $N=o(n^3)$. Let $P_j:A_j\to B_j$ be the matching at $j\in Y$, $T_j$ its inverse. Use $F,G,H$ for the three projections on $XY,XZ,YZ$, $g=2G-1$. Suppose $S\subset Y$ has $|S|/n\to\rho>0$ and $K(S)=o(1)$, where
$$
 K(S)=n^{-4}\sum_{j,e\in S}\sum_{x\in A_j\cap A_e,\ v\in B_j\cap B_e}
             G(T_j v,P_e x)G(T_e v,P_j x).
$$
Call these sequences admissible. Let $\rho_*$ be the supremum of possible limiting label densities over admissible sequences. If one exists, then $\rho_*\ge\rho>0$ and it is attained. Indeed take one system of order at least $i$ with all three errors (edge density, $N/n^3$ and $K(S)$) at most $1/i$ from a sequence of limiting density within $1/i$ of the supremum, with label density within $1/i$ of its own limit.

Use an arbitrary list $\mathcal L$ of ordinary rectangles
$$
 \begin{array}{c|cc}
     &u&v\\\hline
   j &x&a\\
   o &y&r
 \end{array}
 \qquad j,o\in S,\quad x=T_j u,\ a=T_j v,\ y=T_o u,\ r=T_o v .
$$
Each $(j,o,u,v)$ is allowed at most once. Put $q=q(x,a,y,r)$ equal to the number of copies of this ordered entry tuple in $\mathcal L$. Write $\lambda_i=\sigma_i(g/n)$ and $B(t)=\sum_{i\le\lceil t\rceil}\lambda_i^2$ with zero padding. For every $A_n\to\infty$ we obtain
$$
         \boxed{\quad n^{-4}\sum_{\mathcal L}
               \big(\rho/\rho_*-B(A_n q)\big)_+=o(1).\quad}          \tag{1}
$$
In particular at maximal label density the full conclusion of rectangle residuals (2) holds on **every** list. There is no cut assumption on $G_S$, the $XZ$ projection on the edges with labels in $S$. There is also a local version. For $0<b<1$ let low occurrences satisfy $B(A_n q)\le b$. At almost every admissible triple $j,o,u$, the number of low completions $v$ is at most
$$
           \left(\tfrac14\min(1-\rho/\rho_*,b)+o(1)\right)n.        \tag{2}
$$
If the low occurrences have positive mass on a subsequence, for every fixed $\rho<\rho'<\rho/b$ one obtains, after further extraction, an admissible sequence on induced blocks of fixed positive relative size with label density exceeding $\rho'$. In particular $\rho/b\le1$. All assertions also hold after transposing the system. The fraction in (2) refers to free **symbols**. Section 6 describes the exceptional symbol pairs when the free coordinate is a label.

## 2. A bounded kernel with two kinds of invariance

Choose a rank $k$ with $\sqrt k\lambda_{k+1}=o(1)$ and write $g=D+U$ for the leading $k$ terms and the residual in entry units. Pass to limits $B(k)\to\beta$, $\tau=1-\beta$. Row and column probability norms of either piece are at most one by projection on the other side. Put $C=Ug$, using pointwise products. The two swaps of rectangle residuals (3) give
$$
 \begin{split}
 C(x,P_j y)&=C(y,P_j x) &&(x,y\in A_j,\ j\in Y),\\
 C(T_j v,P_e x)&=C(T_e v,P_j x)
     &&(x\in A_j\cap A_e,\ v\in B_j\cap B_e,\ j,e\in S)
 \end{split}                                                       \tag{3}
$$
up to vanishing full mean absolute errors, with denominators $n^3,n^4$ respectively. Indeed the swaps for both $U$ and $g$ have a minus sign and vanishing mean square error. Use Cauchy and the separate partial injections on each domain. We do not require uniform integrability of $U^2$.

For arbitrary separate bounded unit weights the mean of $DU$ against their product is bounded in absolute value by $\sqrt k\lambda_{k+1}$, by testing the weighted rank-$k$ matrix against the residual. In particular $C$ is cut-close to $U^2$, and $1-C$ to $D^2$. There is a sequence $0\le L\le1$, approximable in probability $L^2$ to each fixed tolerance by rectangular steps of bounded complexity, with
$$
             \|C-L\|_\square=o(1),\qquad \mathbb E L\to\tau .      \tag{4}
$$
Use [step transfer (4)](step-transfer.md) on $C$, of bounded probability $L^2$ norm. On every fixed approximating partition, clipping the block means to $[0,1]$ costs $o(1)$ in $L^1$ by the two cut comparisons with nonnegative squares. The arbitrarily small $L^2$ error from these fixed partitions to the slowly increasing diagonal approximation shows that clipping the latter also costs $o(1)$ in $L^1$. Clipping preserves the step approximation property.

Both identities (3) hold for $L$ in **mean square**. At each fixed label or label pair, test the difference of the two evaluations of $L$ against itself. Replacing the first difference by that for $C$ costs $o(1)$ uniformly. Indeed the other difference is bounded and approximable by steps on these domains, by the separate injections, allowing an exchange of the two axes. Fixed step tests cost $o(1)$ by (4) after reindexing, while approximation error costs at most a constant times its $L^2$ norm in full units. Now use (3). This step does not multiply an unbounded cut error by a second unbounded test.


## 3. The second swaps force commutation

Take the singular expansion of $L$ in probability units. Pass to limits of the singular values and keep the positive limits $s_i$ in decreasing order, denoting the corresponding coordinates by $\xi_i(x),\zeta_i(z)$. Each fixed coordinate is eventually bounded by $2/s_i$ by the singular equations. The error in probability $L^2$ of the expansion
$$
                  L_m(x,z)=\sum_{i\le m}s_i\xi_i(x)\zeta_i(z)
$$
tends to zero in the order $\lim_{m}\limsup_n$, where $m$ ends at a whole equal-value block and we stop at the last block in the finite case. This follows from bounded-rank approximation at fixed tolerance. If there are no positive limits then $\tau=0$ and the kernel conclusions below are trivial.

We recall the limiting argument of angular rectangles to specify the actions and their laws. Use compact product coordinate spaces with the indicated bounds and pass to limiting coordinate laws $\mu,\nu$ on the two parts. Independently sample a uniform label $j$ and take the probability law $\pi_{j,n}$ of $(\xi(x),\zeta(P_j x))$ on its matching, arbitrary for an empty matching. Extract a limit $(\pi,I)$ in distribution of this random measure and $1_S(j)$. For almost every $\pi$ the marginals are $\mu,\nu$ by the cuts of $F,H$ applied to a countable dense collection of continuous tests. The mixture of $\pi$ is $\mu\times\nu$ by the cut of $G$ and degree concentration. With
$$
                   l(p,q)=\sum_i s_i p_i q_i
$$
in $L^2(\mu\times\nu)$, the first identity (3) for $L$ gives $l(p,q')=l(p',q)$ for two independent draws $(p,q),(p',q')$ from almost every $\pi$. Indeed pass first with $L_m$ on both sides. The unrestricted cross marginal has density at most one in the full denominator, and the matching-size weights tend in mean to $1/4$. The two cross laws at the limit are product measures, so we can let $m$ increase. In particular $0\le l\le1$ almost everywhere, by the approximation of $L$.

The operator on $L^2(\pi)$ with kernel $l(p,q')$ is self-adjoint. Its singular systems are the two orthonormal coordinate families. Its products with its adjoint in either order are equal, so for every positive singular value the corresponding coordinate spans agree. They are finite dimensional. In each such block $p=Oq$ for some orthogonal matrix $O$ given by the mixed second moments. Self-adjointness also gives $O=O^\top$. Use $O$ for the collection of these maps, a measurable function of $\pi$. It pushes $\nu$ to $\mu$ and $\mu$ to $\nu$. For almost every $q$ the law of $Oq$ for an unrestricted random label is $\mu$, by the mixture law. The same holds in the other direction.

We claim that for two independent draws $(O,I),(O',I')$,
$$
                       OO'=O'O\quad\text{if } I=I'=1              \tag{5}
$$
almost surely on every retained block. Here is the limit passage for the common domains. On any fixed initial set of whole blocks use as matrices $O_{j,n}$ the corresponding mixed second moments in $\pi_{j,n}$, block by block. These matrices are uniformly bounded and converge in law with the label indicator. On the matching the squared distance between the two coordinate vectors after this substitution tends to zero in full mean by the preceding limit law. This holds in both directions. Each failed matching evaluation has at most $n^2$ extensions in the two-label test, allowing us to make the substitution there with vanishing squared error at each fixed truncation.

For a fixed bounded continuous test of $\xi(x)$, its integral over $x\in A_j\cap A_e$ in full units is $1/4$ of the unrestricted integral up to $o_{L^1(j,e)}(1)$. Remove one mask by cut with the other label frozen and then remove the other. The same holds for $v\in B_j\cap B_e$. Thus in the limit the two common domains give a factor $1/16$, with independent variables $p\sim\mu,q\sim\nu$, independent also of the label data. For fixed truncations one only needs finitely many coordinate moments in this step. The second identity (3) for $L$ now reads
$$
                    l(Oq,O'p)=l(O'q,Op)
                         \quad (I=I'=1).                          \tag{6}
$$
To remove truncations, each finite-system argument pair in (3) has density at most one in the full denominator by injectivity at fixed labels. In the limit each argument pair has product law conditional on the maps. On each block, (6) equates $q^\top OO' p$ and $q^\top O'O p$ with coefficient the positive singular value. The products of the individual coordinates on the two independent axes form an orthonormal family. Taking these coefficients proves (5).

## 4. Finite classes and the induced hosts

Fix any initial $m$ as above. Write $\mu_m,\nu_m$ for the coordinate marginals and $O_m$ for the action on these coordinates. Condition on $I=1$. The support of the resulting law consists of pairwise commuting symmetric orthogonal matrices, by continuity of the commutator and (5). They are simultaneously orthogonally diagonalizable. Indeed decompose at any nonscalar member and recurse on its invariant eigenspaces. Thus at most $2^m$ actions occur on this conditional law.

For $\nu_m$-almost every $q$, the unrestricted image law is $\mu_m$. The conditional image law given $I=1$ has at most $2^m$ atoms and is dominated by $\mu_m/\rho$. Consequently $\mu_m$ has an atom. The inverse direction gives the same for $\nu_m$. All atoms have identical mass and exhaust both measures. To see this, start at an atom $q$ of $\nu_m$ of mass $a>0$. Almost every unrestricted map is a measure-preserving bijection and sends it to a $\mu_m$-atom of exactly mass $a$. The unrestricted law of this image is $\mu_m$ itself. This proves uniformity on a finite set, and the inverse maps do the same for the other marginal. Denote the common number of points by $h$. The unrestricted actions between these sets need not commute.

Partition $X,Z$ by nearest marginal atom into $X_i,Z_l$ of sizes $(1/h+o(1))n$. Almost every label matching carries the first partition to the second by a permutation $\pi_j$, with $o(n^2)$ exceptions among edges. Indeed in the limit almost every coupling is supported on one of the finitely many permutation graphs. The atom cells are continuity sets, so the minimum matching error over these permutations tends to zero in mean. Assign a minimizing permutation to each label. Put
$$
        Y_{il}=\{j:\pi_j(i)=l\},\qquad
        p_{il}=\lim_n h|S\cap Y_{il}|/n .
$$
Pass to a further subsequence for the finitely many limits. By the cut of $G$, the edges on $X_i\times Z_l$ have mass $1/(2h^2)+o(1)$. Up to $o(n^2)$ exceptions these are exactly the edges on $X_i\times Y_{il}$, so by the cut of $F$ we have $|Y_{il}|/n=1/h+o(1)$. Also every row and column of $(p_{il})$ has sum $h\rho$.

On $X_i\times Y_{il}\times Z_l$ use the induced partial Latin system padded by isolated vertices to the largest of the three class sizes. Its edge density tends to $1/2$, and the count of four-edge configurations is still subcubic because $h$ is fixed. With $S\cap Y_{il}$ its unsigned record count is bounded by the original unnormalized count, since all four arms and both occupied crosses survive in the original host. Thus
$$
                        0\le p_{il}\le\rho_* .                    \tag{7}
$$
This is also valid at $p_{il}=0$. At $\rho=\rho_*$ every entry equals $\rho$. In that case the selected actions send each atom to every other target atom with equal probability. Fixing one selected action to identify the two supports, the group generated by its products with the other selected actions is abelian of exponent two and acts transitively on the atom set. After taking its faithful image the action is regular, since an element fixing one point fixes every translate of that point. In particular $h$ is a power of two in this maximal case.


## 5. Residual averages on the two positions

Define
$$
 \begin{split}
 Q_X(y,r)&=2\mathbb E_z G_S(y,z)U(r,z)^2,\\
 Q_Z(u,v)&=2\mathbb E_a G_S(a,v)U(a,u)^2 .
 \end{split}                                                       \tag{8}
$$
In either kernel we can replace $U^2$ by $C$ in mean absolute error. For example, freeze $y$ and test by the sign of the error at each $r$. The two weights on $z,r$ are separate and the cost is at most $2\sqrt k\lambda_{k+1}$. Next replace $C$ by $L$ in the same norm, at vanishing cost by (4). Both row and column means of either $Q$ equal $\rho\tau+o_{L^1}(1)$. Indeed both margins of $G_S$ are $\rho/2+o_{L^1}(1)$ by the cuts. The row and column square means of $U$ are $\tau+o_{L^1}(1)$ by separated projection spread in [adaptive triangles §2](../adaptive-triangles.md). Equivalently, the latter follows for cut purposes from the first swap (3) by testing its two sides with a row or column weight and removing the other incidence mask by cut.

At a fixed truncation in §4 pass to limiting means $l_{il}$ of $L$ on $X_i\times Z_l$. They lie in $[0,1]$ and both their row and column averages are $\tau$, by the same spread and cut approximation. The step matrix of these means approximates $L$ in $L^2$ with error tending to zero in the order $\lim_m\limsup_n$. In fact $L_m$ is approximable on this partition with vanishing error at each fixed $m$, since coordinates concentrate at the nearest atoms. Block means minimize the squared error.

For each fixed $i,l$ the degree of $y\in X_i$ in $G_S$ into $Z_l$, divided by $n$, equals $p_{il}/(2h)+o_{L^1(y)}(1)$ there. Use the permutation property on edges and the cut of $F$ with $S\cap Y_{il}$. The corresponding column statement follows by $H$. Thus the two $Q$ kernels, in the same iterated limit and in $L^1$, have block approximations
$$
     Q_X(i,d)\simeq h^{-1}\sum_l p_{il}l_{dl},\qquad
     Q_Z(l,c)\simeq h^{-1}\sum_i l_{il}p_{ic}.                     \tag{9}
$$
Here $i,d$ denote row classes and $l,c$ symbol classes. Replacing $L$ in (8) by a block model costs at most twice its $L^1$ error, irrespective of how large the fixed partition was. By (7), the row and column sums and $0\le l_{il}\le1$, we obtain for either kernel
$$
       \boxed{\quad (\rho-\rho_*\,\beta)_+\ \le\ Q\
                         \le\ \min(\rho,\rho_*\,\tau) .\quad}      \tag{10}
$$
Inequalities here mean that violations have vanishing $L^1$ mass. For the lower bound write $l_{il}=1-(1-l_{il})$. When $\rho=\rho_*$ this proves $Q=\rho\tau+o_{L^1}(1)$ in both orientations. If $\tau=0$ the conclusions also follow directly by the total mass in (8).

There is an exact transport in the limit, which can be proved without passing to any compact model:
$$
    \mathbb E_{j\in S,\ y,r\in A_j}^{\rm full}
          |Q_X(y,r)-Q_Z(P_j y,P_j r)|=o(1).                       \tag{11}
$$
Indeed use $C$ in (8). At $u=P_j y,v=P_j r$, average (3) over $e\in S$ with $F(y,e)H(e,v)=1$. On the first side remove $H(e,P_j r)$ at cost $o(1)$ in absolute mean, leaving $Q_X/4$. For each $y,r$ the vector $1_S(e)F(y,e)C(r,P_e y)$ has probability norm at most one by injectivity and the row bound. The cut of $H$ gives vanishing operator norm for its centred part, and $j\mapsto P_j r$ is injective. For the second side first use $u,v$ as variables and remove $F(T_j u,e)$ by the same argument with column norms. This leaves $Q_Z/4$. Replacing the two $C$ expressions by (8) is legitimate under the partial injections. This proves (11). The first swap alone likewise gives symmetry of both kernels up to vanishing $L^1$ error.

## 6. Consequences for occurrences and completions

Take any sublist of positive mass with $B(A_n q)\le b<1$, using the original multiplicities. Write $M$ for the largest such multiplicity. Choose a separated rank between $\sqrt{A_n}M$ and $A_nM$ by the dyadic argument of [rectangle fractions §2](rectangle-fractions.md). After extraction $\beta\le b$ and $\tau\ge1-b$. Since the new multiplicities are at most $M=o(k)$, [rectangle residuals (10)](../rectangle-residuals.md) gives
$$
              n^{-4}\sum_{\text{sublist}} Q_X(y,r)=o(1).          \tag{12}
$$
By (10) this requires $\rho\le\rho_*\beta$, proving (1) by contradiction at a fixed positive deficit. More precisely, if for every fixed truncation in §4 all $p_{il}\le\rho'$ with $\rho'b<\rho$, the proof of (10) works with $\rho'$ throughout. This contradicts (12), proving the asserted increment on one fixed induced block, with no passage to a vanishing relative block size.

For the local assertions take the sublist of all low occurrences. We may restrict attention to subsequences where its mass stays bounded below, since the claims about almost all triples are automatic otherwise. By (11) and (12) one has
$$
      n^{-4}\sum_{\text{low}} Q_Z(u,v)=o(1).
$$
Indeed a specified $o,y,r$ has at most $n$ extensions by choosing $j$. For any sufficiently slowly decreasing threshold $\eta_n\downarrow0$, put
$$
 R_y=\{r:Q_X(y,r)\le\eta_n\},\qquad
                    \mathcal Z=\{(u,v):Q_Z(u,v)\le\eta_n\}.
$$
We can insist on $r\in R_y$ and $(u,v)\in\mathcal Z$ with only $o(n^4)$ discarded low occurrences. Each of these relations has both row and column densities bounded above, up to $o_{L^1}(1)$ excess, by
$$
        1-\frac{\rho\tau}{\min(\rho,\rho_*\tau)}
                  =\min(1-\rho/\rho_*,\beta).                     \tag{13}
$$
Use the row and column means and upper bound in §5. In particular $\tau>0$ here. Applying [rectangle fractions §4](rectangle-fractions.md) with these $R_y$ proves (2). In detail the cut of $F$ bounds $|P_o(A_o\cap R_y)|$ by $(\min(1-\rho/\rho_*,b)/2+o(1))n$ for almost every $o,u$ with $y=T_o u$. The cut of $H$ halves that bound again on intersecting with $B_j$ for almost every $j$.

When the free coordinate is a **label**, outside the one exceptional symbol relation $\mathcal Z$, almost every $(o,u,v)$ has only $o(n)$ low completions $j$, by Markov. Indeed for almost every pair $(u,v)$ outside $\mathcal Z$ there are only $o(n^2)$ low choices of $(j,o)$ jointly. Inside $\mathcal Z$ we have no upper bound below the trivial one for a prescribed pair. In particular we have not replaced an exceptional symbol relation of fixed positive density by $o(n^2)$ pairs in arbitrary admissible systems. At maximal density the relation has vanishing density by (13) and there is no exceptional set of positive mass. These are restrictions on hypothetical examples, and do not yet exclude a maximal one.


## 7. Thinned synchronized walks and other tests

Apply p1157 [synchronized support §§5–7](../synchronized-support.md) with $I=S$ and any $J\subseteq S$ of density bounded below. For every fixed length $d\ge1$ and $0<\epsilon<1$ with $1-\epsilon<\rho/\rho_*$ put
$$
          s_\epsilon=\min\{i:B(i)\ge1-\epsilon\}.
$$
Retain any $\Omega(n^3)$ transitions $(x,a)\mapsto(P_j x,P_j a)$ marked separately at each $x,a,j$ with $j\in J$. Alternate these transitions and their inverses. For some fixed $c>0$ at least $cn^{d+2}$ walks have at least $c s_\epsilon n^{d-2}$ walks in the retained graph with the same ordered pair of endpoint states. This works starting at either side. At maximal density it works for **every** fixed $\epsilon>0$ below one. This is a positive proportion assertion for longer walks, not a full spectral law on every list of walks.

In fact the separated rank used in synchronized support §6.2 in a contrary sequence has $B(k)\le1-\epsilon$. Its mixed pairing in (13) there equals $-\tfrac14\mathbb E wQ_X+o(1)$ for the nonnegative weight $w$ of the marks on the first state, of mean bounded below. The upper endpoint for $\beta$ and (10) give a fixed negative bound since $\rho-\rho_*(1-\epsilon)>0$. The polynomial and covariance argument there is unchanged. For the other side use $Q_Z$. The condition $J\subseteq S$ can be weakened to negligible unsigned mass on $J\times S$, provided that $S$ still has negligible mass on its own square. The latter is used for commutation in (5).

The compact argument has another consequence at maximal density. Let $C$ be **any** uniformly bounded array obeying the two identities (3) in full mean absolute error. Then
$$
       2\mathbb E_z G_S(y,z) C(r,z)
                      =\rho\,\mathbb E_{a,z} C(a,z)+o_{L^1(y,r)}(1) . \tag{14}
$$
The transposed assertion also holds. By affine rescaling suppose $0\le C\le1$. The row and column means are asymptotically constant in absolute mean. Indeed in the first identity (3), for fixed $x,j$ with $F(x,j)=1$ average over $y\in A_j$ using the full denominator. The two sides give half the row mean at $x$ and half the column mean at $P_j x$, respectively, with vanishing absolute mean error by the two cuts, reindexing $x\mapsto P_j x$ on the second side. Hence the row and column means agree along almost every edge. Expanding their squared difference and using the cut of $G$ gives the same on independent vertices. Now the argument of §§2–5 applies starting directly at (4). In particular one may use any bounded Lipschitz function of a fixed number of entries $gU_i$ at the same position, using distinct separated ranks. This is a joint distribution test at one position. It does not by itself permit taking products on arbitrarily many different positions.

## 8. Why cross-commutation on a bipartite graph does not suffice

[OBSTRUCTION, exact limiting model] In (5) the same selected label distribution occurs twice. Merely requiring commutation between two different positive subfamilies need not force finite coordinate laws. Here is a compact example verifying the coordinate and operator constraints of §§3–4 in that weaker setting. It makes no claim of realization by a half-regime host.

Take the atomless uniform distribution on the real group $O(2)$, choosing the determinant fairly and the angular parameter uniformly. Vectorize a draw and multiply by $\sqrt2$ to obtain $p\in\mathbb R^4$. Its coordinates have second moment matrix the identity and mean zero. Use the same law for $q$ and the kernel $l(p,q)=1/2+p^\top q/8$ in $[0,1]$. The four coordinates give a singular block of value $1/8$. The constant coordinate is fixed. On the matrix space take the following orthogonal involutions, with $A,B$ independent uniform plane reflections:
$$
   X\mapsto AX\quad(1/4),\qquad X\mapsto XB\quad(1/4),
                 \qquad X\mapsto AXB\quad(1/2).
$$
Each preserves the law and the unrestricted random image of any $X\in O(2)$ has the full law. The first two cases give a uniform element of the opposite component, the third of the original component. Left and right reflections commute across the first two cases, so (6) holds on that positive cross rectangle. Distinct left reflections need not commute, and likewise on the right. The coordinate law remains atomless. Thus the finite-atom step would require extra information for that extension.


## 9. Checks and continuation

[DATA] [Integer checks](check_commuting_residuals.py), seed 1157361, exhaustively checked 53,366 nonempty commuting lists of distinct involutions on sets of orders two through seven, including two transitive lists. On 416 cyclic shift models they tested 64,896 response inequalities, 47,444 transports and 4,508 zero responses. Arbitrary partial Latin tables gave 4,826 expansions of (11) retaining the swap and both mask errors. Finite dihedral variants of §8 gave 234 uniform image laws and 713,180 cross-family comparisons. The computations check the finite identities, not the limiting reductions.

[Continuation] [Mixed power swaps](mixed-power-swaps.md) treats the higher product restriction. It uses two different partial symbol maps with the same row map, rather than taking independent copies of (14).

