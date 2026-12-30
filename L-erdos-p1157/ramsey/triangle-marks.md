# Arbitrary marks incident to high intercalate triangles

[PROOF modulo partite removal, provisional hand proof] The following is a **density** conclusion on the given marks. No control on the locations of the marks within any one matching is required. The graph is formed from the ambient table before marking. We use [triangle threshold](triangle-threshold.md), including the common column estimate from [triangle overlap](../triangle-overlap.md).

## 1. Statement

Let an arbitrary partial Latin table have order $m$. Let $G$ be a simple graph on the labels whose edges have intercalate fraction $f\ge1-\theta$, normalized by **all** rows. Let $E$ be any set of occupied cells and
$$
     w_i=\frac{\#\{\text{marked cells of label }i\}}m,\qquad
     \omega=\mathbb E_{b,i,j}G(b,i)G(b,j)G(i,j)w_i .
$$
Thus the triangle count is weighted at only **one** label. Suppose for fixed $\omega_0>0$
$$
            \omega\ge\omega_0,\qquad \theta\le\omega_0^4/25.       \tag{1}
$$
In every $q$-colouring of $E$, for fixed finite $q$, there are $\Omega_{\omega_0,q}(m^3)$ monochromatic nontrivial matched rectangles all four of whose entries are in $E$. In particular this holds on the marked set itself by taking $q=1$. The implied constant is qualitative. A sufficient condition more generally is
$$
            (\omega-2\theta)_+^2>\theta+\sqrt{14\theta}             \tag{2}
$$
with fixed positive slack. For (1), the left side in (2) is at least $(23/25)^2\omega_0^2$ and the right side is at most $(1/25+\sqrt{14}/5)\omega_0^2$, which is smaller.

For example, if in a sequence every label apart from $o(m)$ has high neighbourhood spanning at least $\zeta m^2$ ordered high edges, for fixed $\zeta>0$, any marks of fixed positive ambient density $\delta$ have $\omega\ge\delta\zeta-o(1)$. Here the high threshold can be $1-o(1)$ or satisfy (1) with a suitable lower bound. No uniformity of the triangle count over vertices is needed if the weighted condition itself is used. Conversely a sequence of positive-density marks with subcubic matched count must have $\omega=o(1)$ on every such graph with uniform $\theta=o(1)$.

## 2. Carrying marks back from a column

Fix a helper $b$. Write $D=N_G(b)$, $H$ for the adjacency indicator of $G[D]$ padded with zeros, and $P_i$ for the actual involution given by a label. For a row $y$ and column $v$ define $F_b(y,v)$ to be one if the following all hold and zero otherwise.

* The cell $(y,v)$ has a label $s\in D$.
* It is in an actual intercalate of $s$ and $b$.
* The opposite $s$-cell $(P_b v,P_b y)$ is marked.

For each $i\in D$ the number of $y$ with $F_b(y,P_i y)=1$ is at least $m(w_i-\theta)$. Indeed the intercalates cover at least $(1-\theta)m$ inputs and exchange the two $i$-occurrences bijectively. This is a joint condition on label and mark before the removal argument.

Use $B_D$ as in triangle threshold and put
$$
           K(y,u)=\mathbb E_v F_b(y,v)B_D(u,v).
$$
For $i,k\in D$ put $U=P_kP_i$ on rows. Call a path from $x$ active if it is actual and $F_b(x,P_i x)=1$. Its probability $p_{ik}$ on uniform rows is at least $(w_i-2\theta)_+$ since the missing $k$ step costs at most $\theta m$ inputs by injectivity. Define
$$
                \mu_{ik}=\mathbb E_x 1_{\rm active} K(x,Ux)
$$
with zero on undefined paths. An active path has $K(x,Ux)>0$ from its own column. The reciprocal calculation now gives
$$
               \mathbb E_{i,k}1_{D^2}(i,k)
                      \frac{p_{ik}^2}{\mu_{ik}}\ \le\ 1,           \tag{3}
$$
with $0/0=0$. In fact Cauchy bounds the ratio by the integral of $1/K(x,Ux)$ on active paths. For given $x,u$ exactly $mK(x,u)$ pairs give an active path from $x$ to $u$. This proves (3) on the original denominator even if most inputs of some label are unmarked.

## 3. Weighted lower bound before the swaps

Let $a(i,k)=\mathbb E_j H(i,j)H(k,j)$ and $d_j=\mathbb E_i H(i,j)$. Set $p=0$ outside $D^2$ and $w'_i=(w_i-2\theta)_+$. At fixed $b$,
$$
 \begin{split}
 \mathbb E_{i,k} a(i,k)p_{ik}^2
  &\ge\mathbb E_j d_j\,\mathbb E_i H(i,j)(w'_i)^2\\
  &\ge \mathbb E_j(\mathbb E_i H(i,j)w'_i)^2
   \ \ge\ (\mathbb E_{i,j}H(i,j)w'_i)^2 .
 \end{split}
$$
Averaging also over $b$ and using Jensen gives at least $(\omega-2\theta)_+^2$. By (3), the contribution from $\mu_{ik}<r$ is at most $r$ for any $r>0$, since $a\le1$. Thus
$$
           \mathbb E_{b,i,k} 1_{\mu_{ik}\ge r}a(i,k)
                             \ge (\omega-2\theta)_+^2-r.           \tag{4}
$$
All restrictions here allow $i,k$ to depend on $b$.

Now fix such $b,i,k$ and use $A=D\cap N_G(i)\cap N_G(k)$. In [triangle threshold (3)](triangle-threshold.md) require additionally $F_b(y,P_s y)=1$ at the endpoint $P_s y=P_h u$. In the four free variables $x,a_1,a_2,h$ the resulting density is
$$
        \mathbb E_{x,y} T_A(x,y) K(y,Ux)\ \ge\
                             a(i,k)^2(\mu_{ik}-\theta)_+^2,        \tag{5}
$$
using zero at undefined $Ux$. Indeed fix the column $v$ in $K$ and restrict **both** $x,y$ to
$$
          J_v=\{z:Uz\text{ is actual},\
                         F_b(z,v) B_D(Uz,v)=1\}.
$$
The desired conditions on $y,v$ and $Ux,v$ then hold. By the common column Cauchy estimate in triangle threshold §3 the lower bound is $a^2(|J_v|/m-\theta)_+^2$. The average of $|J_v|/m$ over $v$ is at least $\mu_{ik}$ since that latter average additionally restricts $x$ to active paths. This proves (5). In particular we need not identify the column $v$ of this last test with the column of the initial $i,k$ path.

## 4. A marked tetrahedron

Choose $r$ strictly between the two sides of (2). The same fourteen interchange costs as in [triangle threshold §§3–4](triangle-threshold.md) apply with fixed $b,i,k$ since the restrictions are made by indicators on the original denominator. By (4) and Cauchy the total density in the seven free variables after these steps is at least
$$
   \big((r-\theta)^2-14\theta\big)
        \big((\omega-2\theta)_+^2-r\big)^2 .                       \tag{6}
$$
Each retained triple after freezing $y,h,a_1,i$ has a common root on the column $t=P_b y$. The original cell at the root is $(P_s t,t)=(P_b P_s y,P_b y)$ by the tested interchange. It is marked by the definition of $F_b$. Choose a common colour of positive mass.

Use the four faces of [triangle moves §5](triangle-moves.md) in the transposed chart of triangle threshold. On each face now require the represented actual cell to belong to $E$ and have this colour. The roots still pass all four tests since all their cells coincide at a marked cell. Face-disjointness and bounded output multiplicity are unchanged. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) again supplies the required positive density of proper accepted tuples. This proves the statement. No independence of marks from the paths, and no completion of the table, has been assumed.

## 5. Checks and subsequent stronger input

[DATA] [Checker](check_triangle_moves.py) tested the actual first factor of the marked column, path mass, reciprocal inequality, (5), the fourteen-swap budget, output mark, disjoint faces and multiplicity. On 12 boards of orders 4 and 8, including holes, it checked 1,494 slices, 80 reciprocal sums and 576 link bounds. There were 654,826 raw records (393,620 marked), 612,278 transported records (372,928 marked), 17,071 frozen layers and 5,892 proper tuples in the selected largest layers (807 marked).

[UPDATE] [Local triangles §6](../local-triangles.md) now directly uses actual interchanges at a common input. For the graph of §1, the marked local triangle density is at least $\omega-3\theta$ by the union bound. In fact one can subtract $3\theta$ times the ordered triangle density, counting the marked inputs of the $i$ label before excluding failures on each triple. Thus the later local theorem supersedes the qualitative thresholds in this note and [triangle threshold](triangle-threshold.md). See the [independent derivation](fano-roots.md) in §12.

