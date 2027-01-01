# Composition directions of a signed Latin table

[PROOF, provisional hand proof] The three odd boards in [quartet equality](quartet-equality.md) are initially independent. Here we study an extra compatibility condition, as well as a test on the underlying table that needs no sign search. All spaces and tensors in this note are real. No asymptotic or completion hypothesis is implicit.

## 1. The letter graphs

Let $T\subset X\times Y\times Z$ be a full Latin table of order $m$. Give each entry one sign $t(x,y,z)$. View $t$, extended by zero, as a trilinear form. Write $M_a$ for the signed permutation with rows $Y$ and columns $Z$ at $a\in X$, and $M_u=\sum u_a M_a$. Define
$$
 U_X=\{u:\ M_uM_a^\top+M_aM_u^\top=2u_a I\ \text{for all }a\in X\}. \tag{1}
$$
Rotate for $U_Y,U_Z$. Reversing the other two parts gives the identical space. Indeed testing against $u$ gives $M_uM_u^\top=\|u\|^2 I$. For $u\ne0$ multiply (1) on the left by $M_u^\top$ and on the right by $M_u$, then cancel the scalar. Thus this definition is invariant under every permutation of the roles. More generally, use orthonormal coordinates on three spaces of equal dimension and require (1) by linearity in the test vector $a$ with $u_a$ replaced by $\langle u,a\rangle$.

The unsigned graph $\mathcal G_X$ uses letters $X$ as vertices. At two different entries $(a,y,z),(a,y',z')$ join the owners $b,c$ of $(y,z'),(y',z)$. Allow loops and repeated edges. Give this edge the sign minus the product of $t$ on the four entries of this rectangle. Then (1) says exactly
$$
                   u_b=\operatorname{sign}(bc)\,u_c .              \tag{2}
$$
The diagonal equations hold automatically. Each connected component with positive sign on every closed walk contributes one dimension, given by a signed indicator. Every other component forces zero throughout. Indeed propagate a value from a root along paths. This includes isolated vertices.

In particular $\mathbf 1\in U_X$ is precisely oddness of the $YZ$ signing at all $X$ matchings. A nowhere-zero member suffices for oddness after multiplying each $X$ slice by the sign of that member. This switching changes neither of the other oddness conditions since on their boards it is a row or column switch.

## 2. A rotation lemma for trilinear forms

For a trilinear form on three Euclidean spaces of equal dimension, **contraction of any two composition directions belongs to the third space of directions**, and its norm is the product of their norms. If two spaces contain nonzero vectors, all three have the same dimension
$$
                              r\in\{1,2,4,8\}.                    \tag{3}
$$

To prove closure take unit $u\in U_X$, $v\in U_Y$. Write $xy$ for contraction into $Z$. By (1) the maps $x\mapsto xv$ and $y\mapsto uy$ are isometric isomorphisms. Use them to identify both inputs with $Z$. Now $e=uv$ is a two-sided unit and the two given directions become $e$. Write $\phi(x,y,z)=\langle xy,z\rangle$. By (1),
$$
\begin{aligned}
 \phi(x,y,z)+\phi(x,z,y)&=2\langle e,x\rangle\langle y,z\rangle,\\
 \phi(x,y,z)+\phi(z,y,x)&=2\langle e,y\rangle\langle x,z\rangle.
\end{aligned}
$$
The slice of the output $e$ is therefore $J_e=2ee^\top-I$. Also
$\phi(x,x,z)=2\langle e,x\rangle\langle x,z\rangle-\|x\|^2\langle e,z\rangle$.
Hence $x(J_e x)=\|x\|^2 e$. Testing this against every $z$ and polarizing in $x$ proves (1) at the output $e$. Rescale, including zero, to conclude.

Multiplication by one fixed unit direction embeds either remaining direction space isometrically in the other, in both orders of contraction. Thus the dimensions agree. With the identifications just made, all three restricted spaces are the same $r$-space with a unital bilinear norm composition. Here is the dimension argument for completeness. Left multiplication on this space by orthonormal vectors in $e^\perp$ gives $r-1$ skew orthogonal matrices $A_i$ which anticommute in distinct indices, by polarizing norm composition. On the complexification the commuting involutions $\mathrm i A_{2j-1}A_{2j}$ split the space into joint eigenspaces of equal dimension, since $A_{2j-1}$ flips just the corresponding sign. Thus $2^{\lfloor(r-1)/2\rfloor}$ divides $r$. This excludes $3,5,6,7$ and all $r\ge9$.

## 3. Two common boards

Suppose the $XY$ and $XZ$ boards $H,K$ read the **same sign** at each real entry and are odd at $Z,Y$ respectively. Let $k=H\mathbf1=K\mathbf1$. By §§1–2,
$$
 \mathbf1_Y\in U_Y,\qquad \mathbf1_Z\in U_Z,\qquad
 k\in U_X,\qquad \sum_a k_a^2=m^2 .
$$
In particular $H,K$ are Hadamard, by (1). The isometries of §2 here are explicitly $H/\sqrt m,K/\sqrt m$ from the $Y,Z$ spaces to $X$, and the unit is $k/m$. The output reflection formula gives the matrix identity
$$
          \sum_a k_a M_a=H^\top(2kk^\top/m^2-I)K
                         =2\mathbf1\mathbf1^\top-H^\top K .        \tag{4}
$$
Thus the absolute row sums are constant on each component of $\mathcal G_X$. On every component where they are nonzero the sign of $k$ supplies the switch of §1. Even if zero rows occur, the union of **all** components with consistent signs carries this switch. The matrix of a signed component indicator of size $s$ has product with its transpose $sI$. Distinct such matrices have disjoint support and their two mixed products with a transpose sum to zero by (1).

In unsigned terms, write $c_A$ for the number of components on axis $A$. We have proved
$$
                  c_Y=c_Z=r\in\{1,2,4,8\},\qquad c_X\ge r.         \tag{5}
$$
Exactly $r$ components on $X$ are sign-consistent. Hence **the two given boards extend by a common $X$ switch to three common odd boards if and only if $c_X=c_Y$**. In particular two common odd boards already suffice if the third letter graph is connected, or more generally if it has no more components than the other two. If it is connected then $|k_a|=\sqrt m$ everywhere. With three common boards and all graphs connected all three sets of line sums are constant, with the same value $\pm\sqrt m$, by contraction and summing all entries. Thus $m$ is a square in this case.

Common signs on two boards can be tested after switching: for a prescribed pair $H,K$ this asks if $H_{xy}K_{xz}$ is a product of three unary signs on $T$, an affine system over $\mathbb F_2$. With freedom to choose the boards one can instead impose both rectangle systems directly on the same entry variables. None of these switch tests is assumed automatic for [independently signed lists](finite-odd-lists.md).

## 4. Integral restrictions and an odd-class criterion

Still assume two common boards. Write $A,B,C$ for components on $X,Y,Z$ respectively and call a component active if its sign constraints are consistent. Choose one sign function $\epsilon_A$ on each active $A$ as in (2). Take $\epsilon_B=\epsilon_C=1$ on their components. Define
$$
          E_{ABC}=\sum_{T\cap(A\times B\times C)}
                   t(x,y,z)\epsilon_A(x)\epsilon_B(y)\epsilon_C(z)
$$
when $A$ is active. The signed sums over each fixed $x\in A$ are $E_{ABC}/|A|$, by closure under contraction of the other two indicators. The two analogous identities hold at $y,z$. In particular $E_{ABC}$ is divisible by all three class sizes. For any two of the three active classes, e.g. $B,C$,
$$
             \sum_{A\ {\rm active}}\frac{E_{ABC}^2}{|A|}
                       = |B|\,|C| .                             \tag{6}
$$
This is the norm identity of §2. For every $x$ outside the active components the signed sum on $B\times C$ is zero, so the matching at $x$ meets every such block in an even number of entries. In particular **one odd-sized component on either $Y$ or $Z$ suffices for extension**. Sum over the other part, or contract that component with the all-ones vector.

For any singleton active component the matching gives a size-preserving bijection between the other two active component lists, including their unions. In fact a signed permutation carrying one direction space onto another carries minimal nonempty supports onto minimal nonempty supports. A singleton component can also be inactive if its loop signs conflict. For a common pair as above each singleton on $X$ is active as well. Indeed each loop comes from an intercalate, and on an intercalate the four signs are the same four entry signs when read at either other pivot.

The direction calculation gives a separate bound without any common signing. For **one** odd board at $X$, $c_X$ is at most the largest $d$ with $2^{\lfloor(d-1)/2\rfloor}\mid m$. Use the $c_X$ orthonormal component directions, identify the other two spaces by the first direction, then repeat the commuting involution argument of §2 in dimension $m$.

## 5. Cycle tests and the order-sixteen boundary

For two lists at $Z$, let $l$ be the length of one relative cycle for two different labels. With two common boards $H,K$, the product of the $2l$ signs on this cycle, read in $H$, is $(-1)^{l-1}$ by [odd matching cycles §1](odd-matching-cycles.md). Read instead in $K$. At consecutive rows the products of their two $K$ entries are opposite by the common column's $Y$ test. Thus $l$ is even and the total is $(-1)^{l/2}$. Consequently
$$
                 l\equiv 2\pmod 4
$$
for both tested directions. This holds even with erasures for any complete relative cycle on which [quartet transport (3)](quartet-transport.md) holds on the first board. Restrict its real coefficients to the cycle rows and columns. Normalizing the second matching to the positive diagonal gives the same identity (1) of odd matching cycles on that block, since the argument excluding eigenvalue $-1$ does not divide by any off-diagonal entry. Only actual entries of the cycle are used on the second board. The statement requires coincidence of signs on these entries after any chosen switches.

For **three independent** odd boards, the pointwise product of their three readings on an actual entry gives a single signing with product $-1$ on every such relative cycle, on every axis. Indeed the other two boards each give $(-1)^{l/2}$ by the preceding alternation. This parity test alone does not yield oddness on every rectangle.

For the [star factorization (4)](star-factorization.md) adjoin the identity matching $0$ and use $X$ for the matching labels. Take the sign on a cell to be the sign of its initial endpoint $y$, with the identity all positive. At the final endpoint $z$ it differs from the original endpoint reading by a constant per matching. Hence there are two common odd boards. Here $c_Y=c_Z=2$, both components of size eight, whereas the $X$ components have sizes $1,1,7,7$. Only the two singleton components are active. The line sum vector $k$ detects just the identity component. This illustrates both the failure of switching in general and the distinction between an active class and a nonzero row sum. No simultaneous independent third board exists in this order by [finite odd lists](finite-odd-lists.md).

For a general signed factorization the two vertex graphs agree. Their components are the orbits generated by $(P_a P_b)^2$ for the mate involutions, including the identity. At the common endpoint $y$ the two crossed owners are $P_bP_a y$ and $P_aP_b y$. Hence the number of these orbits always belongs to $\{1,2,4,8\}$. This also applies under the hypotheses of [star defects](star-defects.md) via the full colour reduction there.

[Checker](code/check_codex_composition_directions.py) tests 16,453 signings after $X$ switching on reduced Latin tables through order four, with 19 common pairs, plus the order-eight and order-sixteen signed factorizations. It uses exact component propagation and all products between the computed indicator bases. It is a finite check only.
