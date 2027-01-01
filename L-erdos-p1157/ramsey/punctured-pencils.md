# Three-colour pencils after deleting points

[Local hand proof, provisional.] This note uses only finite binary geometry. The application is the unrestricted offset in the [four-colour optimization](four-palette.md). The pencil colours below are auxiliary, with three possible labels even though the blocks have four colours.

## 1. A punctured no-rainbow estimate

Colour the nonzero elements of a finite binary vector space $D$ with three colours. Assume $u,v,u+v$ never have all three colours for independent $u,v$. Mark a set of holes of density $d$ in $D$, including zero. The initial colouring covers the nonzero holes as well. Let $T$ be the probability that $u,v,u+v$ are all present and monochromatic for independent uniform draws $u,v$ with replacement. Then for $d\le1/16$,
$$
                     T\ge t(d)=1/16-3d/4+5d^2/4.                  \tag{1}
$$
In particular $t(1/16)=21/1024$. In the growing dimension limit we also use
$$
          t(d)=21/1024-3(d-1/16)\quad(d>1/16)                     \tag{2}
$$
as a lower bound with error $o(1)$. Fill holes down to the first threshold leaving zero a hole, and then remove them again. A point changed costs at most three times its mass. For $|D|\ge16$ the first threshold is integral and no rounding error is needed.

**A proper subspace.** Colour the edges between elements of $D$ by their sum. In any complete graph of order at least two with this no-rainbow-triangle property and three available colours, some colour graph is disconnected. For a direct induction the order-two case is immediate. Suppose all three colours connect, delete one vertex $v$, and take a disconnected colour $a$ on the remainder by induction. Between any two $a$-components all edges have one common colour, since a change along an $a$-edge would give a rainbow triangle. Each component must have an $a$-edge to $v$. If $vw$ has colour $b\ne a$, all edges between the component of $w$ and any other component must have colour $b$, by using an $a$-neighbour of $v$ there. Two distinct such colours at $v$ are impossible whether the two neighbours occupy the same or different components. This proves the assertion.

In the sum colouring the component of zero in colour $a$ is the span $H$ of its colour class. Hence $H$ is proper. Every outside coset is monochromatic in one of the other colours, since translation along each $a$-edge preserves that outside colour. Densities used in the proof refer to the full group. Denote by $s$ the density of $H$.

**Small span, $s\le1/8$.** Write $p_i$ for the three present masses. Count agreeing present pairs among the three positions. A fully present triple contributes one plus twice the monochromatic indicator. A triple with one hole contributes at most one. A triple with at least two contributes zero. The latter event has probability at least $d^2$ by pairwise independence. It follows that
$$
                  2T\ge 3\sum p_i^2 -1+d^2.
$$
Since $p_a\le1/8$, the sum of squares is at least $1/64+(7/8-d)^2/2$. Half of the resulting right hand side exceeds or equals (1) by $9(1/16-d)/16$.

**A monochromatic outside half.** If the whole complement has colour $b$, enlarge $H$ to a hyperplane if necessary. This covers in particular the index-two case. Now $s=1/2$. Let $d_i,d_o$ be the hole masses inside and outside, and $w$ the present mass of colour $b$ inside. On the hyperplane treat both the holes and these $b$ points as missing. With missing mass $r=d_i+w$, the same agreeing-pair count for two colours gives monochromatic mass in full units at least
$$
                   s^2/4-3sr/2+5r^2/4 .
$$
Indeed use $3(s-r)^2/2$ for the lower pair count and $s^2-r^2$ as the upper mass contributing a first agreement. Additionally triples with one present inside $b$ point and two present outside points supply at least $3w(s-2d_o)$. For each inside point the allowed pair comes by translation on the outside coset. This pays for the linear loss in $w$ since $s-2d_o\ge s/2$. The quadratic term only increases with $w$. The resulting bound is at least $t(d_i)\ge t(d)$.

**Index four with both outside colours.** Now $s=1/4$. Let $w$ denote the present mass in $H$ of colours other than $a$. Inside $H$ deleting mass $r=d_i+w$ leaves monochromatic mass at least $s^2-3sr+2r^2$, by inclusion-exclusion and pairwise independence. Each other colour occupies at least one full outside coset before deletions. Using one such coset for each gives an additional $3w(s-2d_o)$ by the preceding translation argument. In total
$$
 \begin{split}
 T&\ge s^2-3sd_i +2(d_i+w)^2-6wd_o\\
  &\ge s^2-3sd_i +2d_i^2-(9/2)d_o^2 \ge t(d).
 \end{split}
$$
For the last inequality use $d^2-d_i^2\le d_o/8$ and $d_o\le1/16$. This proves (1).

## 2. Pencils of actual matrix readings

Let $f,B$ be as in four-palette (7), with the zero colour fixed. Write $E$ for the nonzero points with $f(x)\ne0$, and extend $f(0)=0$. Use full-space densities $e_i$ of the three nonzero values, $e=\sum e_i$, $s_2=\sum e_i^2$ and $s_3=\sum e_i^3$. For $x\in E$ put
$$
                   D_x=\Pr_y[y,y+x\in E].
$$
The quotient $V/\langle x\rangle$ has nonzero points corresponding to lines $L$ through $x$. Give them colour $M_L^{-1}f(x)$ where $M_L$ is the matrix line sum. This is a three-colouring with no rainbow line, since the seven matrices in any plane use at most two values. Delete all cosets meeting $E$, including the zero coset. The hole density is **exactly** $2e-D_x$.

For a three-space $W$ with exactly one error $x$, the three quotient points are present. The zero colour has $k_0=4$ and the remaining three lines have distinguished colours given by this pencil. Thus $A(W)\ge1$ and $A(W)\ge3$ when the pencil is monochromatic by four-palette §5. For $x$ fixed, a random plane through $x$ corresponds to a uniform line in its quotient. Sampling independent uniform vectors there and requiring all three points present already excludes dependent draws, so the conditional line probability is at least $T$ of §1. In particular with $I(W)$ marking the event of a single error and monochromatic pencil,
$$
        \mathbb E I \ge 7\mathbb E_x 1_E(x)t(2e-D_x)-o(1).          \tag{3}
$$
The factor seven counts all possible positions of the unique error. This samples the same actual error set for every pencil.

## 3. Multiplicities at one and two errors

Let $j$ be the number of errors in $W^*$ and $j_i$ the counts by nonzero value. Let $l$ and $r$ count unordered same-nonzero-value triples of errors that are collinear and independent respectively. Then
$$
 A(W)\ge j-2\binom j2+2\sum_i\binom{j_i}2-3l-2r+2I(W).           \tag{4}
$$
At two equal errors the zero colour has $k_0=3$, giving cost at least two. At two different errors nonnegativity suffices. For $j\ge3$ with both values or more present there are at least $j-1$ unlike pairs, making the right hand side nonpositive. For three equal collinear errors the penalty removes the entire charge. For three equal independent errors the charge is one. On $W$ subtract the linear map taking the three independent points to their common value. This leaves exactly one error at their sum and preserves all line readings. For at least four equal errors, $2\binom j3\ge j$ suffices. Together with §2 this proves (4).

Take uniform $W$. Write $L$ for the full probability of $x,y,x+y$ having the same nonzero value of $f$. Then
$$
        L\le s_2,\qquad L\le\mathbb E_x1_E(x)D_x .
$$
There are seven collinear and 28 independent triples in $W^*$. Their expected same-value counts are $7L$ and $28s_3+o(1)$ up to the negligible rank losses. In (1)–(2) the slope is at most $-19/32$ everywhere on the two open intervals. By (3) the last term of (4) consequently gives at least $14e\,t(2e)+(14\cdot19/32)L-o(1)$. Thus the part of the mean score on planes **meeting** $E$ satisfies
$$
 \begin{split}
 \mathbb E[A\,1_{j>0}]
 &\ge 7e-42e^2+42s_2-(21-14\cdot19/32)L-56s_3+14e\,t(2e)-o(1)\\
 &\ge 7e-42e^2+
 \frac{21+14\cdot19/32-56e}{3}e^2+14e\,t(2e)-o(1) .                \tag{5}
 \end{split}
$$
The second line is for $0\le e\le1/10$ and uses $s_3\le e s_2$, $s_2\ge e^2/3$. The dependence on $D_x$ improves the bound precisely when many equal-valued error triples are collinear. Separately, using only $j-2\binom j2+\sum_i\binom{j_i}2$ as a lower bound gives $7e-35e^2-o(1)$ throughout. We do not need to use (2) when its right hand side becomes negative.

## 4. Structural comparison and zero-hole sharpness

The proper-span conclusion in §1 is covered by the more general projective structure theorem of [Chun, Douthitt, Ge, Huynh, Kroeker and Nelson, Theorem 1.7](https://arxiv.org/pdf/2505.13781#page=4). Take the last nonempty layer in the nested sequence. It uses at most two colours, so the remaining colour lies in a proper subspace. Translation along that remaining colour then gives the coset assertion used here. Their [Theorem 6.8](https://arxiv.org/pdf/2505.13781#page=22) gives a decomposition into pieces with at most two colours for connected modular matroids under the indicated simplicity condition. The elementary induction in §1 suffices for our binary case.

For the comparison without positive-density holes the binary constant $1/16$ is asymptotically sharp. Give the complement of a hyperplane a single colour. Inside use independent fair choices of the other two colours at nonzero points. This always avoids a rainbow line. A monochromatic line must be inside, which has probability $1/4+o(1)$, and each inside line is monochromatic with probability $1/4$. Average over the choices and use (1) with just the zero hole. By contrast in the larger class of complete-graph Gallai colourings the limiting three-colour minimum fraction is $1/25$, by [Li, Broersma and Wang, Theorems 1.3–1.4](https://arxiv.org/pdf/2006.04879#page=3). Indeed for sufficiently large order the lower bound for all three-colourings matches the Gallai construction there. An ordered triangle in the binary sum colouring has differences $u,v,u+v$ for a uniform independent pair conditioned on full rank. The binary translation condition matters.

These comparisons do not give a priority determination for the estimates with holes or the application to matrix pencils. The improved continuation to density $.08$ is in [clean hyperplane §3](clean-hyperplane.md).

