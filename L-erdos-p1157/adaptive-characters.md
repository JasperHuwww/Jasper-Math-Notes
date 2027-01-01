# Private characters on the two inputs of a Latin table

[PROOF, provisional hand proof] The statement uses the [compact diagonal lemma](compact-diagonal.md). The compact coefficients of [phase transport §2](phase-transport.md) are used again, now sorted locally at each input. A row and a column family need not be mutually orthogonal.

## 1. Statement

Use $F,G,H,f,P_z$ and (1) of [phase transport](phase-transport.md). Identify $X,Y$ with finite abelian groups of order $n$. Suppose that apart from $o(n^2)$ occupied entries,
$$
          P_z x=A_z x+b_z(x),\qquad b_z(x)\in b_z^0+B_z,         \tag{1}
$$
where $A_z:X\to Y$ is an isomorphism, $B_z\le Y$ and $\sup_z |B_z|<\infty$. The groups, isomorphisms and shift subgroups can all vary. With probability normalization we have
$$
 \boxed{\quad
   \sup_{|v|\le1}\mathbb E_x\max_{\chi\in\widehat Y}
        |\mathbb E_y f(x,y)v(y)\overline{\chi(y)}|=o(1).
 \quad}                                                         \tag{2}
$$
The direction exchanging $X,Y$ also holds. In particular every additive splitting of one input gives cancellation against arbitrary products on the three pairs, as detailed in §6. The half-density and subcubic assumptions on a partial Latin table imply (1) of phase transport. They do not supply the affine assumption here.

Delete the exceptional entries first. This costs $o(1)$ in the displayed norm and preserves the three cuts and the flip. We work with a nonprincipal ultralimit throughout. To disprove (2) one could first take a subsequence with the norm bounded below.

## 2. Local classes within a family

Call a phase $D$ a row phase if $D(x,y)=\psi(x)(y)$ for an arbitrary map $\psi:X\to\widehat Y$. A column phase has the form $\xi(y)(x)$. Use
$$
 c_D=\operatorname{proj}_{\mathcal K}(f\bar D),\qquad
 w_D(x)=\mathbb E_y|c_D(x,y)|^2
$$
for row phases, and interchange the inputs for the column weight. As in phase transport §2 we use bounded compact representatives for $c_D$. These definitions are for arbitrary sequences of phases. Multiplication by any bounded unary commutes with the projection, by invariance of the subspace and its orthogonal complement.

We spell out the limiting set conventions. Unary sets are sequences modulo vanishing measure of their symmetric difference. Their measure is the ultralimit. Countable disjoint unions can be represented by taking finite unions with cutoff tending to infinity sufficiently slowly that their measures converge to the sum. This is possible by diagonalization on finite initial lists and gives convergence in the limiting measure metric. Similarly for countably many bounded functions pasted on disjoint sets. Level sets of a bounded limiting real function may be taken by continuous approximation in this algebra, or by ordinary level sets of representatives at continuity thresholds of the limiting distribution. In particular its positive set is a countable union of positive-threshold sets. Null sets in a unary space stay null under substitutions by partial bijections with full denominators.

For two row phases define their agreement set $E(D,D')$ in $X$ to be the union of the positive-mass level sets of $\psi(x)\overline{\psi'(x)}$. Levels here are arbitrary sequences of characters, taken modulo equality on an ultrafilter-large set. Distinct levels are disjoint in the limit, so only countably many have positive mass. These sets are symmetric and transitive in the sense
$$
             E(D,D')\cap E(D',D'')\ \subseteq\ E(D,D'')
$$
up to null sets. On each level the quotient is a fixed unary phase of $y$. Thus on the full agreement set
$$
                D c_D=D'c_{D'},\qquad w_D=w_{D'}.                \tag{3}
$$
On its complement the two subspaces $D\mathcal K,D'\mathcal K$ are orthogonal after restriction. Indeed the largest remaining level mass tends to zero, since otherwise a maximizing sequence would be a missing positive-mass level. For any bounded test of $y$, Parseval bounds the mean square of its Fourier coefficient at this varying quotient frequency by the largest mass times its squared norm. Cauchy handles the row test. This proves orthogonality for unary products and then by closure. All statements apply separately to column phases.

## 3. Countable lists and local energy

In each family choose a finite or countable list of phases $D_i$ with unary supports $S_i$ on their indexing input, subject to
$$
  S_i\subseteq\{w_i>0\},\qquad
  S_i\cap S_j\cap E(D_i,D_j)=\varnothing\quad(i\ne j),          \tag{4}
$$
modulo null sets, where $w_i=w_{D_i}$. For a row list and every unary set $A\subseteq X$,
$$
       \sum_i\mathbb E 1_A1_{S_i}w_i\le\Pr(A).
$$
Indeed the supported subspaces are orthogonal and the summands are the squared norms of projections of $1_A f$. In particular $\sum_i1_{S_i}w_i\le1$ almost everywhere.

Choose the list so that for **every** phase $D$ in the family,
$$
               \{w_D>0\}\subseteq\bigcup_i S_i\cap E(D,D_i).    \tag{5}
$$
To construct it take the supremum of total energy over finite lists. Concatenate a sequence of finite lists approaching it, removing from each new support the portion already represented by earlier terms using (3). A finite list's removed pieces were already counted with the same weights, without duplication by transitivity and (4). Thus the resulting countable list reaches the supremum. Any phase violating (5) could be adjoined on the missing part with positive energy gain, contradicting the finite supremum by truncating the old list.

Write $R,C$ for the two lists. At a fixed continuity threshold $\tau>0$ for all their weights put $S_i^\tau=S_i\cap\{w_i>\tau\}$. In either family at most $1/\tau$ terms are present at any input up to null sets. Define
$$
         h_R=\sum_{i\in R}1_{S_i^\tau}D_i c_i,\qquad
         h_C=\sum_{j\in C}1_{S_j^\tau}D_j c_j.                   \tag{6}
$$
Here and below $c_i=c_{D_i}$. The tails converge in $L^2$ by orthogonality and the sum of the **measures** of the tail supports tends to zero by the weight bound. We use representatives bounded by $1/\tau$, clipping if necessary. For each family
$$
              \langle F,h_R\rangle=\tfrac12\sum_{i\in R}
                       \mathbb E 1_{S_i^\tau} w_i                \tag{7}
$$
in the limit, and likewise for $h_C$. For the constant-function term note that the trivial row phase has zero coefficient by the cut of $f$. On its agreement set (3) gives zero weight, and elsewhere we have orthogonality. The $f$ term follows directly from projection. No orthogonality across families was used.

## 4. Comparison at a typical pivot

Choose a typical pivot sequence as in [compact diagonal §6](compact-diagonal.md) for all ordered pairs of listed kernels. We can make this choice inside any sets of pivots of density bounded below. Impose also vanishing active flip error and, for all listed row terms,
$$
    \mathbb E_x\left|\mathbb E_y (H(y,z)-1/2)|c_i(x,y)|^2\right|
       \longrightarrow0                                         \tag{8}
$$
with the exchanged conditions using $G$ for column terms. These costs vanish in pivot average by the cuts, holding the first argument fixed. At this chosen sequence, (8) now holds for **every** row phase, even one chosen using the sequence. In fact (5) and (3) give identical moduli on countably many pieces taken from the list, and on the remaining part the coefficient is zero. Truncate those pieces to prove (8). This extension uses coverage by all positive weights before thresholding. The column assertion follows in the same way.

For a row phase $D$ let $D'$ be the column phase given on active $y=P_z x$ by
$$
                    D'(u,y)=\psi(x)(A_z u).
$$
Extend arbitrarily elsewhere. On the active square
$$
        D(x,P_z u)/D'(u,P_z x)=\psi(x)(b_z(u))                   \tag{9}
$$
is of bounded type with separate unary factors by (1). The correspondence is bijective on the active maps of frequencies since $A_z$ is an isomorphism. As in phase transport §3, the flip implies
$$
       c_D(x,P_z u)
          =-\overline{D(x,P_z u)}D'(u,P_z x)c_{D'}(u,P_z x)
                      +o_{L^1}(1)                              \tag{10}
$$
on the active square. To justify the replacement, the residuals have vanishing cut on the full board. Substitution uses a separate partial bijection on each input and the ratio in (9) preserves vanishing cut. After replacement the two compact kernels differ, with the indicated sign and phase, by a compact cut-small error, which tends to zero in $L^2$. Taking mean squares over active $u$ at each $x$ and using (8) in both orientations gives
$$
                         w_D(x)=w_{D'}(P_z x)                   \tag{11}
$$
almost everywhere on the active domain. For a prescribed column phase one can choose its row preimage, so this assertion works both ways. Furthermore agreement sets of two row phases are transported to the agreement sets of their images on active indices. The frequency quotient is relabelled by a single bijection of character groups and the input by $P_z$. A positive level on the restriction is exactly a positive restricted piece of a global level, up to null sets.

## 5. Returning on the same pair

Consequently at almost every active $x$ the row terms present in (6) are in bijection with the column terms present at $y=P_z x$. Map each row term to the listed term agreeing with its image at $y$. Existence and preservation of the threshold follow from (5), (3) and (11), and uniqueness and injectivity from (4) and transport of agreement. Applying the same argument to the inverse gives surjectivity. Only countably many null exceptions are needed.

For a given pairing $i,j$ split the corresponding $x$ further by the countably many positive-mass levels of the frequency difference between the image of $D_i$ and $D_j$ at $y$. On each such unary piece (10) holds with $D_j,c_j$ on the right, by (3), for the restricted first argument $x$ and **all** active second arguments $u$ in mean. The phase quotient of $D_i(x,P_z u)$ and $D_j(u,P_z x)$ is now (9) times one fixed character of $u$. This formula holds literally on the diagonal too, taking representatives of the unary piece inside the exact level set. Use the row-restricted typical-pivot assertion for $c_i,c_j$, with the minus sign included. We obtain
$$
                  D_i(x,y)c_i(x,y)=-D_j(x,y)c_j(x,y)            \tag{12}
$$
on the actual diagonal in mean on this piece. The conclusion concerns the fixed listed representatives. We did not evaluate (3) at a singular pair to deduce it.

There is one further representative issue for the sum in (6). Choose the typical sequence also so that the mean absolute errors of replacing each $h_R,h_C$ on the diagonal by its first $L$ terms tend to zero as $L\to\infty$ after the order limit. This can be imposed on a subsequence of cutoffs tending to infinity. Indeed the pivot averages of these errors are bounded by the full-board $L^1$ errors by disjointness. For any prescribed positive-density pivot sets, choose a subsequence of cutoffs with the excluded fractions at tolerances $1/l$ summing to less than a quarter of the prescribed lower density, and use the same finite-list choice as in compact diagonal §6. The pointwise sums of listed terms on the diagonal also have vanishing tails in mean since the sums of their support measures are finite. Thus (12) gives
$$
               \mathbb E_x G(x,z)|(h_R+h_C)(x,P_z x)|\to0 .
$$
If the pivot average stayed positive we could have selected the sequence from the positive-density sets where this failed. Hence $\mathbb E F|h_R+h_C|\to0$.

Equation (7) for the two families forces both sums of energies to vanish. Taking countably many common continuity thresholds decreasing to zero and using (5) shows that $c_D=0$ for every row or column phase. A violation of (2) chooses a row phase, a column test and a unary row phase aligning the inner means, contrary to this conclusion.

## 6. Moving additive tests

For uniform independent $p,r\in Y$ and $x\in X$, the conclusion implies
$$
     \sup_{|A|,|B|,|C|\le1}
      \left|\mathbb E f(x,p+r) A(x,p)B(x,r)C(p,r)\right|=o(1).   \tag{13}
$$
Here is the additional argument needed for the arbitrary pair weight $C$. Cauchy in $(p,r)$ removes $C$. At fixed $x,x'$ the new convolution kernel is $f(x,p+r)f(x',p+r)$, and the product of the other factors separates in $p,r$. The normalized operator norm of this kernel equals its maximum absolute Fourier coefficient by orthogonality and reflection. Average first over $x$ with $v=f(x',\cdot)$ in (2), uniformly in $x'$. This proves (13). Conversely (13) implies (2) by setting $C(p,r)=v(p+r)$ and factoring the chosen character at the two summands.

For occupancy this means that the mass of hits on every such moving mask is half the mask mass up to a uniform additive $o(1)$. For general partial Latin splittings the qualitative implication of [moving glue §1](ramsey/moving-glue.md) has different hypotheses and does not give (13). The present proof does not cover arbitrary Latin matchings.
