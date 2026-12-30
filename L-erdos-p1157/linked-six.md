# Two signed extensions through a common six-cell configuration

[PROOF, provisional hand proof] The hypothesis for the main result is positive density and one subcubic box direction. No small reversal count, spectral bound or half-density assumption is required. The construction uses two applications of graph triangle removal and the hereditary statement of [binary six §§1–4](binary-six.md). It gives signed length eight in both complementary parts on a common binary support, with simultaneous links among arbitrarily many such supports.

## 1. Links from real cells

Use $X,Y,Z$ in that order. Write $M_x$ for the matching $X\to Y$ at $x\in Z$, and $P_b$ for the matching $X\to Z$ at $b\in Y$. Let $U$ be any positive-density partial Latin table. In §§1–3 all shadows $F,G,H$ and all matches are in $U$. A cell at $(p,b)$ is linked from a cell at $(a,s)$ when
$$
     F(p,s)G(a,P_s p)=1,\qquad F(a,b)H(s,P_b a)=1.                 \tag{1}
$$
This means that the position $(a,s)$ has one move to row $p$ and one to column $b$. We do not require these moves to land on the same position. Their four arms, as well as both specified cells, are in $U$.

For any dense mark $J\subset U$, there are $\Omega(n^4)$ ordered pairs of cells with the first in $J$, the second in $U$ and (1) satisfied. In particular the forward degree divided by $n^2$ stays away from zero in probability on actual cells. Here and below this means that the mass below a threshold tends to zero as $n\to\infty$ and then the threshold decreases to zero.

First count triples $(a,s,b)$ with the cell at $(a,s)$ in $J$, $F(a,b)=1$ and $H(s,P_b a)=1$. They are triangles with sides $XY$ in the projection of $J$, $XZ$ in $G$ and $YZ$ in $H$. There are $\Omega(n^3)$ by graph removal since the cells of $J$ give edge-disjoint triangles. For each fixed $b$ keep the resulting $(a,s)$ as the $XY$ edges of a second triangle graph. Use $G$ on $XZ$ and on $YZ$ use
$$
               H(s,u)\,F(M_u^{-1}s,b).
$$
For each kept $(a,s)$ the genuine choice $u=P_s a$ completes a triangle since $F(a,b)=1$. They are edge-disjoint at this fixed $b$. On a linear set of $b$ there are quadratically many of them, so removal gives $\Omega(n^4)$ choices in total. Put $p=M_u^{-1}s$. The resulting cells satisfy (1) and $F(p,b)=1$. Conversely $(a,s,p,b)$ recovers $u$. This proves the count. The lower-tail assertion follows by taking a contrary dense mark of low degrees.

No quasirandomness of $F$ was used to insert the final $F(p,b)$. The second triangle graph must be built after fixing $b$.

## 2. Simultaneous extensions

Suppose now $\min(C_X,C_Y,C_Z)=o(n^3)$ in an ambient table containing $U$. With letters in $Z$, there are $\Omega(n^4)$ ordered records of the form
$$
 \begin{array}{lll}
 A=(u,r,x), & C=(c,v,x), & E_1=(c,r,h),\\
 B=(u,s,y), & D=(d,v,y), & E_2=(d,s,j)                             \tag{2}
 \end{array}
$$
in $U$, where the three rows, three columns and four symbols are distinct within each part. Each of these records has $\Omega(n^2)$ real cells of $U$ linked from **all six** cells. We can require
$$
                m_E((c,r),(d,s))=o(n)                              \tag{3}
$$
for the ambient two-move multiplicity of [correlated six §1](correlated-six.md). Its value is the number of common swap neighbours of the two outer positions. The binary relation is
$$
             A-B+C-D-E_1+E_2=2e_x-2e_y-e_h+e_j                     \tag{4}
$$
with each cell standing for its incidence vector. In particular only $h,j$ have odd degree.

Indeed by §1 a positive fraction of the $n^2$ positions $(p,b)$ are actual cells linked from a positive-density subtable $U_{p,b}$ of $U$. Apply binary six to each such subtable. Its §2 counts paths below $\tau n$ in the **ambient** multiplicity with lower constant independent of fixed $\tau>0$. Use its §3 in the chosen subtable, then its §4 with $\tau$ sufficiently small to remove equal letters and other degeneracies. The constants for each fixed $\tau$ are uniform over all the subtables above by their common density floor. Decrease $\tau$ slowly. This gives $\Omega(n^6)$ choices of the record and target. There are at most $n^4$ record descriptions, by specifying $u,v,x,y$. A positive fraction of the descriptions have quadratically many targets.

Each retained record has the following two families of extensions inside $U$.

* At a linked target $(p,b)$, put $z=P_r p,\ w=P_s p$. Take $k=M_z c,\ l=M_w d$, defined by (1). Then
$$
       (p,r,z)-(c,k,z)+C-A+B-D+(d,l,w)-(p,s,w)=e_l-e_k .          \tag{5}
$$
* At that same target take $z'=P_b c,\ w'=P_b d$, $\alpha=M_{z'}^{-1}r,\ \beta=M_{w'}^{-1}s$. Then
$$
       (\alpha,r,z')-(c,b,z')+C-A+B-D+(d,b,w')-(\beta,s,w')
                                                   =e_\alpha-e_\beta . \tag{6}
$$

The first pairs of output labels coincide only if $(p,k)$ is a common neighbour of $(c,r)$ and $(d,s)$, and the second pairs only if $(\alpha,b)$ is such a neighbour. Their exceptional target mass is at most $2n\,m_E((c,r),(d,s))=o(n^2)$. Each fresh variable in (5) depends injectively on $p$, and each fresh variable in (6) injectively on $b$. Indeed the fixed matchings give partial injections in both directions. Each within-branch equality $z=w$ or $z'=w'$ is impossible. Equalities with any old vertex of the corresponding type cost $O(n)$ targets, as do cross-branch coincidences of fresh vertices by fixing $p$ first. Thus one may insist that the five new vertices in each branch are distinct from the old ones and from the other branch. The symbol of the target cell itself can also be taken fresh. At fixed $p$ it is injective in $b$, and at fixed $b$ injective in $p$, so collisions with old and either branch's symbols cost only $O(n)$ targets.

Both signed relations use eight different cells on thirteen vertices, with the same four common cells $A,B,C,D$. Keeping also $E_1,E_2$, the two branches and the actual target gives fifteen different cells on twenty-one vertices. For each record there are $\Omega(n)$ such joint extensions whose new vertices are mutually disjoint between extensions. Select greedily, since each specified new vertex costs $O(n)$ choices. This gives signed boundary differences in two parts with the same four middle cells. It does not shorten either signed relation to length six.

## 3. Iteration and the extra condition at a small reversal count

For each fixed $k$ one obtains $\Omega_k(n^{4k})$ ordered lists of $k$ pairwise vertex-disjoint records (2), such that **every** cell of each later record is linked from **every** cell of each earlier record. Use the common positive-density target set as the next subtable. Remove cells touching any earlier record vertex at cost $O_k(n)$. Fixed iteration keeps a positive density floor at every stage, and all lower constants can be chosen before the final slow decrease of the cutoff in (3). The links refer to the ambient $U$. Individual witnessing arms of different links may coincide.

If in addition $K_3(X,Z;Y)=o(1)$ in the ambient table, one can impose the two common-probe inequalities of [correlated six (1)](correlated-six.md) with its ambient $f,h,R$ at every record, on a fixed convergent profile. Also one can require the lower bound on $m_U$ at the common ambient rank in its §5. In §2 simply use that result on $U_{p,b}$ before summing over targets. Its uniform constants at each density floor and the ambient rank choice are essential here. This does not impose an extra surplus on a specified probe from (5) or (6).

[DATA] [Checks](code/check_codex_linked_six.py) on 37 boards include 680,114 links from the two graph descriptions, 503,821 joint targets, 288,555 pairs of signed identities with distinct outputs and 115,161 full fifteen-cell supports counted with descriptions. The tests include cyclic and dihedral tables with deletions. They are finite identity tests, with no small-box assumption imposed on the examples.

[Update] [Complete links](complete-links.md) keeps every witnessing arm for the forward links, with all new vertices distinct except the specified repetitions. Its §5 explains why those formal diagrams alone do not force a shorter integer relation.
