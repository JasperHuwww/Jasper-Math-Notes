# Arithmetic of three common odd boards

[PROOF, provisional hand proof] Suppose a Latin table of order $m>8$ admits **one entry signing** which is odd on each of its three projections. By [composition size](composition-size.md) all three letter graphs have the same number of components, one or two. Here are integral restrictions on the sizes. In particular **order 24 is impossible** for this common-sign problem.

## 1. Modulo four and a singleton

Write $k_X,k_Y,k_Z$ for the three line-sum vectors. All entries of each vector agree modulo four. Indeed the rows of a sign Hadamard matrix have pairwise distance $m/2$ even. The order $m$ is divisible by four by the usual three-row count. For $H$ on $XY$ and $K$ on $XZ$, use [composition directions (4)](composition-directions.md) and $uv\equiv u+v-1\bmod4$ for signs. Since changing the sign of an even integer has no effect modulo four, the common residues obey
$$
                          k_X+k_Y+k_Z=2\bmod 4 .                   \tag{1}
$$
With just one component on each axis this requires $m$ to be a square with $\sqrt m=2\bmod4$, since all sums are the same $\pm\sqrt m$.

If each axis has a singleton component the three singleton letters form an entry. Indeed contract two singleton indicators to get a signed singleton in the third direction. By the two-component bound there is only one possible singleton per axis. Use this entry as the origin of a reduced Latin square with identity $0$. Every translation on each side is an involution by [component cycles §1](component-cycles.md), comparing the identity to each other translation. The singleton output also makes the table symmetric since its diagonal is the zero matching and each other output matching is involutive after identifying rows and columns. Thus the product of two different nonzero letters is the third point of a Steiner triple system on $m-1$ letters. In particular $3\nmid m$ by counting pairs. This is a necessary condition only.

## 2. Two classes per axis

Write $(a,m-a),(b,m-b),(c,m-c)$ for the component sizes with smaller size first. Use the orthonormal basis of positive normalized indicators on each axis. By [composition directions §§2,4](composition-directions.md), in the resulting $2\times2\times2$ tensor the two slices on the first axis are, after class sign switches,
$$
            \begin{pmatrix}p&q\\-q&p\end{pmatrix},\qquad
            \begin{pmatrix}q&-p\\ p&q\end{pmatrix},
            \quad p,q\ge0,\quad p^2+q^2=1 .                       \tag{2}
$$
Indeed the first slice is orthogonal and can be put in this form by row and column signs. Multiplying the second by the transpose of the first gives a skew orthogonal matrix of size two, fixed up to its sign. All class switches preserve all three odd conditions by (2) of composition directions.

For any triple of class sizes $u,v,w$ let $h$ denote the corresponding signed entry of (2). The number $E=h\sqrt{uvw}$ is an integer multiple of $\operatorname{lcm}(u,v,w)$ since the signed sums at each individual letter in a class are constant. The sum of $E/u$ over the four blocks incident to one first-axis class gives its line sum, and similarly on other axes. These sums must pass (1) including constancy on each whole axis. Also
$$
                    a(m-a),\quad b(m-b),\quad c(m-c)                \tag{3}
$$
have the same squarefree part. For example contracting by an unnormalized first class takes the two-dimensional integer lattice of class-constant vectors on $Y$ into the one on $Z$. In indicator bases the matrix has integer entries, and the absolute determinant is $a\sqrt{b(m-b)/(c(m-c))}$ by norm composition. Rotate.

## 3. Order 24 by hand

The connected case fails by §1. With two components the smaller size in any part must belong to
$$
                             1,5,6,7,8.
$$
Indeed by [component cycles §§1,4](component-cycles.md) all relative lengths are $2\bmod 4$, sizes two through four are impossible, and sizes nine through twelve would force $16\mid24$. The squarefree parts of (3) for the five choices are $23,95,3,119,2$, all different. Hence all three smaller sizes agree, say $s$, and put $t=24-s$. Size one is impossible by §1.

From (2) put $P=p\sqrt s$, $Q=q\sqrt t$. On three small classes, or three large ones, the divisibilities give $P,Q$ integral. On mixed classes they give $s\mid tP$, $t\mid sQ$. Also $P^2/s+Q^2/t=1$. Sizes five and seven fail by coprimality since $P\le\sqrt s$, $Q\le\sqrt t$. Size six requires $3P^2+Q^2=18$ with $3\mid Q$, impossible. Size eight requires $2P^2+Q^2=16$, hence $P=0,Q=4$. But then in each axis the small class has line sum divisible by four and the large one has residue two. The two small-class contributions of magnitude four contrast with magnitudes two and four on the large class. This contradicts §1.

## 4. Checking further necessary conditions

[Exact arithmetic script](code/check_codex_component_cycles.py) tests the two-class possibilities by enumerating the absolute integer $E$ at the first block up to $\sqrt{abc}$ and using its square to recover $p^2$. It checks the other seven divisibilities, then computes line sums exactly. It also checks the explicit order-sixteen relative pair of [component cycles §3](component-cycles.md). Among multiples of four from twelve through one hundred the arithmetic filters alone leave no candidate at $12,24,72$. At $28,32,44$ only the three-singleton case of §1 survives these filters. No existence implication follows.

The arithmetic proof requires compatibility. The separate [two-list argument](relative-lists.md) excludes even one full odd board cover at orders $24,28,32$. Order $72$ in this note still requires three common boards. These arguments give no asymptotic exclusion of dense partial tables.
