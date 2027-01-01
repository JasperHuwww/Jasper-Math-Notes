# Cycles of two matchings with odd rectangle signs

[PROOF, provisional hand proof] This concerns the reduced Latin tables of [quartet equality](quartet-equality.md). It also gives necessary tests on two lists for one fixed board. Call a perfect matching of rows to columns **odd** for a sign matrix $H$ if every two distinct edges have sign product $-1$ on their four positions. Signs may be switched on whole rows or columns.

## 1. Two lists

Let $\pi,\rho$ be two odd matchings. Their common edges are allowed in this section. On any cycle of $\rho^{-1}\pi$ of length $l$ the product of all signs of the two matchings, counting occurrences, is $(-1)^{l-1}$. All lengths have the same 2-adic valuation.

Indeed an odd matching signed by $H$ has signed permutation matrix $M$ with
$$
                      HM^\top + MH^\top =2I .
$$
Normalize $\rho$ to the positive diagonal by column permutation and switching. Thus $H+H^\top=2I$. With $M$ from $\pi$ we obtain
$$
                        H-MHM=2M-2M^2.                             \tag{1}
$$
The eigenvalue $-1$ of $M$ is impossible, by testing (1) on an eigenvector on both sides. A signed $l$-cycle has characteristic polynomial $u^l-\epsilon$ for the product $\epsilon$ of its signs. This gives the asserted cycle product, invariant under the normalization. For two distinct cycles $C,D$ of lengths $l,m$, (1) gives $H_{CD}=M_C H_{CD} M_D$. Iterate $\operatorname{lcm}(l,m)$ times. If the valuations differed, one exponent of a cycle product would be odd for the even cycle of larger valuation, and the other exponent even. This negates a nonzero block, impossible.

## 2. A length bound and even multiplicity

Suppose now that $H$ is Hadamard of order $r$. This follows already from having a complete partition of its positions into odd matchings by [quartet equality §4](quartet-equality.md). Every cycle above satisfies
$$
                     l\le\frac{\pi}{2\arcsin(1/\sqrt r)}.          \tag{2}
$$
For $r>4$ each length occurs an even number of times.

Put $S=H-I$, $K=(M-I)(M+I)^{-1}$ and $W=S-K$. Then $S,K,W$ are skew and $S^2=-(r-1)I$. Since $I+K=2M(I+M)^{-1}$ is a particular solution of (1), $W=MWM$. Thus $W$ sends the $\lambda$-space of $M$ into its $\lambda^{-1}$-space. In particular $KW+WK=0$. On a $\lambda=e^{i\phi}$ space this gives
$$
       W^2=-(r-1)I-K^2=-\big(r-1-\tan^2(\phi/2)\big)I .             \tag{3}
$$
Its eigenvalue is nonpositive by skewness. The root on an $l$-cycle nearest to $-1$ has angular distance $\pi/l$, giving (2).

If (3) vanishes, $\lambda+\lambda^{-1}=4/r-2$. This rational number is an integer because $\lambda$ is a root of unity. Indeed $\lambda^j+\lambda^{-j}$ is a monic integer polynomial of degree $j>0$ in $\lambda+\lambda^{-1}$ by the standard second-order recurrence, and equals two for some $j$. For $r>4$ this is impossible, so $W$ is invertible. The complex bilinear alternating form $x^\top W y$ is nondegenerate on every $\lambda$-space. The ordinary bilinear pairing is perfect between the $\lambda$- and $\bar\lambda$-spaces, and $W$ identifies them. Thus each eigenvalue has even multiplicity. For an odd length $l$ use a primitive $l$-th root and for even $l$ a primitive $2l$-th root. Each contributes once on that cycle and does not occur on any shorter cycle. Descending in length proves the claim.

Here is an elementary description inside a single cycle. Switch corresponding rows and columns simultaneously so that its consecutive forward edges are positive except possibly the closing one. Order the cycle from $1$ to $l$. For $j>i+2$ one has $H_{ij}=H_{i+1,j-1}$ by (1). With $M_{i,i+1}=+1$, (1) actually yields $H_{i,i+2}=-1$ and $H_{i,i+3}=+1$. Thus for $j>i$ the correct value is $(-1)^{j-i-1}$, with the opposite value below. Equivalently a further alternating simultaneous switch gives all $-1$ above and all $+1$ below. In this last convention two consecutive rows have the same signs at every column of the block except one, the column of the **second** row. The same holds for any consecutive pair cyclically, up to negation of the comparison. A third odd matching disjoint from both cannot have both consecutive rows mapped into this block. It would have to use that exceptional column on one of them, a forbidden edge. Thus each further matching uses at most $\lfloor l/2\rfloor$ entries of that block for $l\ge2$.

## 3. Other directions

If the matchings are the lists at $Z$ of a Latin square and there is also a board at either other pivot satisfying its own oddness condition, then all cycle lengths for distinct lists are even. For instance on a board $A_{XZ}$ the row function $a(x)=A_{XZ}(x,z)A_{XZ}(x,z')$ is negated by $x\mapsto \pi_{z'}^{-1}\pi_z(x)$ by oddness at $Y$. The column version gives the other case.

If all the relative permutations have only transpositions, normalize one matching to the identity. All matching permutations are then commuting involutions or the identity, since their relative permutations are involutions. They generate a transitive elementary abelian group. An element fixing one vertex fixes all by commutativity, so the action is regular. The lists are all translations of a binary vector space. A dimension of at least four would violate the elementary matrix obstruction of [intercalate cube §2](intercalate-cube.md) on any four-dimensional subspace. Thus here $r\le8$.

In particular **order twelve is impossible for two directions**. By (2) we have $l<6$ since $\sin^2(\pi/12)=(2-\sqrt3)/4<1/12$. The only possible even lengths are two and four and these cannot mix by §1. Four alone would have multiplicity three, excluded by §2. Apply the preceding paragraph. No classification of Hadamard matrices is used here.

See [finite odd lists](finite-odd-lists.md) for a separate check up to order twenty.
