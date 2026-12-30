# Opposite multiplication orders on the same entry labels

[PROOF, provisional hand proof] We give a criterion excluding a second description of a metric piece, and isolate the precise difficulty with using different pieces. All arguments through §3 assume just the two equal-cross bounds (1) of [chart corners](chart-corners.md).

## 1. Statement

There is no mark $A$ of positive lower density with **both**
$$
  Y_i\simeq X_x Z_v,\qquad Y_i\simeq U_v V_x\qquad((x,i,v)\in A),    \tag{1}
$$
where $\simeq$ denotes distance $\le\eta=1/256$ in a group with bi-invariant metric and the three original coordinate sets $X,Z,Y$ are individually one-separated. The new lists $U,V$ can be arbitrary. The second error bound can even be increased to $1/32$. In particular on a single metric piece the maximum number of cells satisfying such an opposite product with the **original** label values is $o(n^2)$.

The shared $Y_i$ is essential for this statement. Replacing it by $Y_i^{-1}$ in the second test allows $U_v=Z_v^{-1}, V_x=X_x^{-1}$ for every metric piece.

## 2. A common row

Suppose (1) holds, with second error $\nu\le1/32$. Choose a row $b$ such that restricting the mark to the symbols it uses at $b$ leaves at least $\delta^2 n^2$ cells, where $\delta=|A|/n^2$. This follows by Cauchy over the symbol degrees. Each retained symbol now satisfies
$$
                   U_v\simeq_{\eta+\nu} X_b Z_v V_b^{-1},
$$
using a subscript to specify the tolerance. For every corner
$$
                (x,i,v),\quad (p,l,v),\quad(p,i,w)
$$
in the restriction, the second description at $p$ gives $Y_lY_i^{-1}\simeq_{2\nu}U_v U_w^{-1}$. The first two cells give $X_p X_x^{-1}\simeq_{2\eta}Y_lY_i^{-1}$. Thus
$$
          X_p X_x^{-1}\simeq_{4\eta+4\nu} X_b Z_v Z_w^{-1}X_b^{-1}.
                                                                    \tag{2}
$$
This compares left quotients without interchanging factors.

There are $\Omega(n^3)$ corners here by chart corners §1. Apply its grouping and discard rules in §2. In one group of row quotients the diameter of $Z_v Z_w^{-1}$ is at most $1/8+8\eta+8\nu<1$. Hence $v$ determines $w$ in this group by separation. The group has at most $n$ output pairs. This contradicts (5) there by Cauchy over $O(n^2)$ keys globally, since the retained mass is still $\Omega(n^3)$. Only the **upper** multiplicity obstruction is used. It needs graph removal, with no tetrahedron or external group inverse theorem.

## 3. Reflected triangles on a piece

Let $A$ be any single piece satisfying just the first description in (1). For $a,b,c$ in row, label and symbol parts respectively, count
$$
 t_A(a,b,c)=\#\{(x,i,t):(a,i,t),(x,i,c)\in A,\ (x,b,t)\in E\}.
$$
The middle cell need not belong to the piece. Then
$$
              \max_b\sum_{a,c}t_A(a,b,c)^2=o(n^3).               \tag{3}
$$
In fact, for fixed $b$, take any assignment $a=a(c)$. On the actual cells $(x,i,c)\in A$ counted in $\sum_c t_A(a(c),b,c)$ one has
$$
                 Y_i\simeq X_x Z_c,\qquad
                 Y_i\simeq X_{a(c)} Z_{P_b x}.
$$
These are precisely (1), with undefined arguments off the relevant cells filled arbitrarily. The sum is $o(n^2)$ uniformly, so the same holds for $\sum_c\max_a t_A(a,b,c)$. At fixed $b,c$ the count summed over $a$ is at most $n$, since $x$ gives $i,t$ and $a$. This proves (3). By symmetry one also has $\sum_a\max_c t_A(a,b,c)=o(n^2)$, either by transposing the argument or by (3) and Cauchy.

More generally, any partial function $x\mapsto t(x)$ can take the place of $P_b$ in this reasoning. The reflected cells need only have a common label and one array of symbol choices depending on $x$ and one array of row choices depending on $c$.

## 4. A restriction on exceptional pairs

Add the half regime, $N=O(n^2)$ and a symmetric label graph $D$ with $\mathbb E DK_3=o(1)$ as in [neighbour octahedra](neighbour-octahedra.md). Let $t_{A,D}$ be the count defining $t_A$ with the additional restriction $D(b,i)=1$ on the representation. Then
$$
                           \sum_{a,b,c} t_{A,D}(a,b,c)
                             =o(n^3).                             \tag{4}
$$ Indeed (3) bounds the sum of squares of the own multiplicities on this triangle list by $o(n^4)$. Equation (3) of [pair Gram](ramsey/pair-gram.md) rules out positive mass there. Repetitions and angles missing the three outer holes cost $o(n^3)$ by the three ordinary flips. Equivalently one may apply [word repetitions (2)](word-repetitions.md) and its proof for the sublist.

In particular, on labels of degree at least $\delta n$ in $D$, take any fixed-error finite cover by disjoint metric pieces from neighbour octahedra §3. Almost all $D$-triangles with both repeated arms covered have their arms in **different** pieces. At each $i$, consider the graph on its actual cells with an edge between $(a,i,t)$ and $(x,i,c)$ when an opposite position has a label $b\in D_i$. The piece index gives a bounded colouring with $o(n^3)$ monochromatic edges in total, apart from the uncovered cells. This gives no equality of the label coordinates in two distinct groups. In a binary block model both repeated arms can already lie in different row blocks.

## 5. Stronger hypothesis reduction and a block example

By [corner maps §3](corner-maps.md) only $C_1=o(n^3)$ is needed for §§1–3 here, including (3). One original separated axis suffices. For (4) the input from pair Gram still needs the stronger host hypotheses.

For clarity an exact complete Latin example illustrates the difficulty with two aligned blocks. Let $G$ be any finite group and take two copies of $G$ in each part. Write the row coordinates in parts zero and one as $x,a$ and column coordinates as $t,c$. Give the entry the xor of the two part indices and the following group coordinate:
$$
 \begin{array}{c|cc}
     &t&c\\\hline
 x&t x&x c\\
 a&(a t)^{-1}&(c a)^{-1}.
 \end{array}                                                       \tag{5}
$$
This is Latin by the index rule and cancellation. The two diagonal entries agree exactly when the other two agree, since $c a t x=1$ is equivalent to $a t x c=1$. At fixed $t x=b$, taking $a=c^{-1}b^{-1}$ gives $(a t)^{-1}=x c$ whenever $t=b x^{-1}$. These are exact reflected hits on the full two opposite off-diagonal blocks. With the common row-first order of multiplication these two blocks use mutually inverse coordinates for the shared labels. A swap into a **different** piece need not give (1) on one piece. This complete model has cubic counts, so it only tests the coordinate inference.

[DATA] [Finite checks](code/check_codex_corner_maps.py) include all 864 of these ordered block matches for the group of permutations of three letters, allowing either index for the initial row and column.
