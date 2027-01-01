# Two different colours cannot both own the pairs of a translated triangle

[Local proof modulo the structural and counting inputs of [fibre nonsails](fibre-nonsails.md). Provisional.] With no sail constraint, for independent uniform Latin tables we obtain with high probability
$$
     \left(\frac{121}{3456}-o(1)\right)N^2
       \le \min B \le
     \left(\frac{329}{9216}+o(1)\right)N^2 .                        \tag{1}
$$
The upper construction works for arbitrary prescribed Latin tables on these bases. Its coefficient is strictly below $19/504$, the sharp value subject to asymptotically minimizing the sails when the Latin tables are uniform. All counts in (1) refer to monochromatic seven-point nonsails.

## 1. Finite optimization

Give each nonzero base point $x$ a label $a(x)$, the colour of the intrafibre block. As in four-palette (7) take the four omissions $g_c(x)=f(x)+M(x)c$ with every matrix line sum invertible. Write $\chi(x,y)$ for the unique owner at the line of distinct nonzero $x,y$. The defining equation of ownership by $c$ is
$$
                     g_c(x)+g_c(y)=g_c(x+y).
$$
For an ordered uniform pair of distinct nonzero points put
$$
 P=\Pr(a(x)=a(y)),\quad
 D=\Pr(a(x)=a(y)\ne\chi(x,y)),\qquad C=3P+2D .
$$
Let $C_d$ minimize $C$ over these data in binary dimension $d$. Then $C_d$ is nondecreasing by restriction to a uniform linear subspace, and
$$
              \frac{\min B}{N^2}=\frac{3+C_d}{108}+o(1)            \tag{2}
$$
for the uniform Latin law, in probability. For the lower bound apply fibre nonsails §§2–4 to a sequence with $B=O(N^2)$. The three singles give $3/2$ per line, and each equal-colour pair contributes $1/2$ plus $1/3$ for a failure of ownership. The expected total per line is $3/2+3P/2+D$. Divide by 54. All intrafibre blocks retain their actual colours. The global normalization gives a permissible set of omissions and their owners. No assumption on the sail count is needed. Conversely a minimizing rule with common charts has no transversal-only nonsails by the injective label argument, which gives the reverse inequality. For prescribed tables randomize the common numberings as in fibre nonsails §5 to obtain the upper direction in expectation, hence by existence.

This deterministic limit can also be approximated with a dimension-dependent error. Pull a finite minimizing rule back by a uniform random linear map from higher dimension. Extend the point data at zero with any invertible $M(0)$ and arbitrary $a(0),f(0)$. Every collapsed line has matrix sum $M(0)$, so the extension remains admissible. A fixed independent pair maps to a dependent pair with probability at most $3/2^d$. Otherwise its image is uniform among independent pairs. The price is at most five, giving
$$
                      C_d\le C_\infty\le C_d+15/2^d .             \tag{3}
$$

## 2. A translated graph

Use full-space densities in this section and leave zero out of the four sets $A_c=\{x:a(x)=c\}$. Put $\alpha_c=|A_c|/|V|$, and let $D_c$ denote the full probability of two independent uniform draws in $A_c$ that either coincide or fail ownership by $c$. Thus in limits $\sum\alpha_c=1$, $P=\sum\alpha_c^2$ and $D=\sum D_c$.

For different $i,j$ and a shift $w$, on $A_i\cap(A_j+w)$ put an edge between distinct $x,y$ if $i$ owns $x,y$ and $j$ owns $x+w,y+w$. This graph is triangle-free. In fact for a triangle $x,y,z$, the three nonzero differences $x+y,y+z,z+x$ form a line. Summing the three edge equations gives zero sum for $g_i$ on that line. Translating all three vertices changes none of the differences and would give zero sum for $g_j$ too. This contradicts the permutation of the constants on the line. There is no restriction on the rank of the three original vertices.

Write $t_i(u)=\Pr_x[x,x+u\in A_i]$ and let $d_i(u)$ be the same probability with failure of ownership or equality imposed. Counting the nonedges including the diagonal as ordered pairs, Mantel's inequality gives at least half the square of the vertex count. Averaging over all $w$, with the starting point $x$ and its translate independent at fixed difference $u$, gives the exact inequality
$$
  \mathbb E_u[d_i t_j+t_i d_j-d_i d_j]\ \ge\
      \tfrac12\mathbb E_u t_i t_j\ \ge\ \tfrac12\alpha_i^2\alpha_j^2. \tag{4}
$$
The last comparison is the second moment bound for the density of $A_i\cap(A_j+w)$. The diagonal convention makes the identity exact at $u=0$. Using $t_i\le\alpha_i$, dropping the negative product from the left and dividing gives
$$
           D_i/\alpha_i+D_j/\alpha_j\ge\alpha_i\alpha_j/2.         \tag{5}
$$
This step is used only for positive masses.

## 3. Combining all six pairs

Take subsequential limits. If $P\ge25/96$, then already $C\ge25/32$. Otherwise put $v=P-1/4=\sum(\alpha_i-1/4)^2<1/96$. Every mass is positive and $\alpha_i+\alpha_j\ge1/2-\sqrt v>1/3$, by testing deviations against a vector with two entries $1/2$ and two entries $-1/2$. Weight (5) by
$$
                    w_{ij}=(\alpha_i+\alpha_j-1/3)/2 .
$$
The weights have row sums $\alpha_i$. Thus
$$
    D\ge\tfrac14\left(\tfrac76 P-\sum_i\alpha_i^3-\tfrac16\right)
      \ge 1/64 .
$$
Indeed $\sum\alpha_i^3\le1/16+(3/4+\sqrt v)v$ by expanding around the mean. This gives $C\ge25/32$, proving the lower side of (1). In (4) both the overlap penalty and the second moment excess remain available.

## 4. A five-bit construction

Project onto five binary coordinates. Index the 32 images by the integers from 0 to 31 in binary. Use identity matrices everywhere and the following two lists in that order. The entries are the integers encoding the two binary bits of the colour or the offset.
$$
\begin{aligned}
 a&=03023020211213211233213201031030,\\
 f&=01112223200131232302011313030302 .
\end{aligned}
$$
In the quotient take independent uniform images, including repetitions. The four label counts are eight each. Of 1,024 ordered pairs the counts of failures within the four classes are $0,16,20,18$, testing $\chi=f(x)+f(y)+f(x+y)$ by binary addition. Hence
$$
                C=3/4+2\cdot54/1024=219/256 .
$$
For a uniform pair of distinct nonzero ambient points the law differs by $o(1)$ as the ambient dimension grows. All line matrix sums are invertible, including when a projection degenerates. This proves the upper side of (1). The [fixed-seed search](search_fibre_prices.cpp) supplied the lists, and the [independent direct check](check_fibre_nonsails.py) verifies the full pair count without using the search score updates. No optimality claim is made for this quotient.

