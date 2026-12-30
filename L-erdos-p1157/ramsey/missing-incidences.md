# Missing incidences in the Pasch comparison

[PROOF, provisional hand proof using the previously checked removal inputs] This strengthens [Pasch holes §§4,6](pasch-holes.md) for arbitrary linear triple systems. It uses two restrictions on a target of the map in [Fano roots §§9–10](fano-roots.md). Both are restrictions on the same missing incidence. The graph estimate is sharp by itself. We make no optimality claim in triple systems.

## 1. Statement

Let $P$ count Pasches in a linear triple system on $n$ points. For each fixed $\epsilon>0$ the condition
$$
                       24P/n^3 \ge 8/39+\epsilon                    \tag{1}
$$
suffices for $\Omega_{\epsilon,q}(n^3)$ monochromatic four-block sets on at most seven points in every fixed finite $q$-colouring of the blocks. With arbitrary marks let $P_j$ count Pasches containing exactly $j$ marked blocks and put
$$
                   W=23P_1+25P_2+26P_3+26P_4 .
$$
For the same conclusion entirely in the marks with any fixed palette on them it suffices to have
$$
                       24 W/n^3 \ge 16/3+\epsilon.                  \tag{2}
$$
For a complete system the stronger $24 W/[n(n-1)(n-3)]\ge5+\epsilon$ of Fano roots still applies.

## 2. Two losses at targets

Select any family of $p$ good Pasches, i.e. ones not in a six-line copy of a Fano plane with one line omitted. Use $M=|\mathcal B|(n-3)$ for the number of block and outside point incidences $(C,s)$ and $r$ for the number of uncovered opposite pairs of selected Pasches, counting multiplicity. For the graph outside $C$ whose three matchings are indexed by $C$, count only triangles and bicoloured squares coming from the selected family. A selected triangle meets neither another triangle nor any square by the diamond argument. Let $n_i$ count $(C,s)$ off the selected triangles with $i$ selected squares at $s$. We use [Fano roots (15),(22)](fano-roots.md), in particular
$$
               15M+18n_3-312p+44r
                     =3(3n_0-n_2)+2(3n_0+2n_1-2n_2).              \tag{3}
$$

Let $H$ be the simple graph of uncovered pairs, $h_x$ its ordinary degrees. Call a letter $x\in C$ missing at $s$ if $xs\in H$. There are
$$
                 L=\tfrac12\sum_x h_x(n-1-h_x)
$$
missing letter incidences, since $x$ belongs to exactly $(n-1-h_x)/2$ blocks. On selected triangles there are exactly $4r$ such incidences. In each of the four triangle descriptions of a Pasch every opposite pair has one endpoint in the block and the other outside, with just this unused colour at that triangle vertex. Thus $Z=L-4r$ counts the missing incidences off selected triangles.

* In the leaf comparison, a missing letter is isolated in the local graph of selected square colours on $C$, but cannot receive either leaf since the source block must contain $x,s$. Thus $n_1+n_2\le3n_0+n_1-Z$.
* In the arc comparison a possible $x\to y$ needs **both** $x*s$ and $y*s$. The former determines the source block, and the latter is used in the second square. At a target of type zero with $j$ missing letters at most $\binom{3-j}2$ arcs remain by exclusion of opposite arcs. The loss from three is at least $j$. At a target of type one only the isolated letter can be missing. If missing, it cannot send either arc, a loss of two. At types two and three all letters are present. Thus $2n_2\le3n_0+2n_1-Z$.

Consequently
$$
                      312p+5L\le15M+18n_3+64r.                    \tag{4}
$$
More precisely we can add $2Z'$ on the left where $Z'$ is the number of off-triangle targets with exactly one or two letters missing. For these the arc loss is at least $j+1$. The argument uses no near-completeness or completion hypothesis.

## 3. A fractional graph inequality

For each $t$ let $R_t$ be a symmetric edge weight in $[0,1]$ supported on edges of $H$ with both endpoints nonneighbours of $t$ in $H$. All variables have the uniform law with replacement. Define
$$
 u=\mathbb E H(a,b),\quad x=\mathbb E R_t(a,b),\quad
 d_a=\mathbb E_b H(a,b),\quad A=\mathbb E_a d_a^2,\quad
 c_{ab}=\mathbb E_t H(a,t)H(b,t).
$$
Allow violations of the triangle inequalities at total cost
$$
    \alpha=\mathbb E_{t,a,b,c}
        1_{abc\text{ triangle of }H}
                  (R_t(a,b)+R_t(b,c)+R_t(c,a)-2)_+ .
$$
Then
$$
     5(1-u)+16x-5(u-A)\le 16/3+32\sqrt{\alpha/3}.                 \tag{5}
$$
For $\alpha=0$ equality occurs for any regular triangle-free graph of degree $n/9$ with $R_t$ the entire permitted subgraph. For example take a bipartite graph on two copies of the residues modulo nine using the two shifts zero and one, and any balanced blow-up. This example concerns only (5).

For the proof put $T=\mathbb E H(a,b)c_{ab}$ and
$$
 e_{ab}=\mathbb E_t(1-H(a,t))(1-H(b,t))(1-R_t(a,b)),\qquad
 e=\mathbb E H(a,b)e_{ab}.
$$
By expansion $x=u-2A+T-e$. The claim will follow from
$$
             T-e\le \tfrac{27}{16}\mathbb E_a(d_a-1/9)^2
                                      +2\sqrt{\alpha/3}.           \tag{6}
$$

On a triangle of $H$ use $D=d_1+d_2+d_3$, $m=\max_{i<j}c_{ij}$ and $S=\sum_{i\ne j}d_i c_{ij}$. Write $\lambda$ for the conditional mean of the triangle violation over $t$ on this triangle. A vertex $t$ avoids the three neighbourhoods with probability at least $1-D+m$ by taking the union of the two neighbourhoods of maximum overlap first. On that event the sum of the three edge deficits is at least one minus the violation. Thus $\sum_{i<j}e_{ij}\ge1-D+m-\lambda$. As shown in §4,
$$
               (2m+D-1)S\le\tfrac{27}{8}m(D-1/3)^2 .              \tag{7}
$$
Weighted Cauchy applied to the six ordered pairs gives
$$
       \sum_{i\ne j}\frac{(d_i-1/9)^2}{d_i c_{ij}}
                             \ge \frac{4(D-1/3)^2}{S}.
$$
Together these imply
$$
       1-\frac{\sum_{i<j}e_{ij}}{3m}
        \le \frac{27}{32}\cdot\frac13
             \sum_{i\ne j}\frac{(d_i-1/9)^2}{d_i c_{ij}}+
                                       \frac{\lambda}{3m}.          \tag{8}
$$

Integrate over ordered triangles with $m\ge \rho>0$ in the full denominator. The excluded triangles have mass at most $\rho$ by averaging the codegree of the first edge restricted to codegree less than $\rho$. The integrated error on the left is at most $e$ by $m\ge c_{ij}$ on each edge. On the right each of the six terms after omitting the prefactor integrates to at most $\mathbb E_a(d_a-1/9)^2$, by averaging the last vertex and then the second. Hence the error in (6) may be taken to be $\rho+\alpha/(3\rho)$. Optimize at $\rho=\sqrt{\alpha/3}$ when positive and pass to zero when $\alpha=0$. This proves (6), and substituting in the expansion yields (5).

## 4. Scalar check

Always $S\le2mD$. When $k=m/D\ge1/3$, renumber with $m=c_{12}$, so $d_3\le D-2m$. Using $c_{13},c_{23}\le d_3$ gives
$$
 S\le mD+(D-m)d_3+d_3^2
    \le mD+(D-2m)(2D-3m)\le D(D-m),
$$
since the last difference is $(D-2m)(D-3m)$. We can assume $2m+D-1>0$. For $k\le1/3$, (7) follows from
$$
    \tfrac{27}{16}(D-1/3)^2-((5/3)D-1)D=(D-3)^2/48\ge0.
$$
For $1/3\le k\le1/2$, use $S\le D(D-m)$ and check the quadratic
$$
             \tfrac{27}{8}k(D-1/3)^2-((2k+1)D-1)(1-k)D .
$$
Its leading coefficient is $2k^2+(19/8)k-1$, positive already at $1/3$. Its discriminant is $(1-k)^2(1-3k)\le0$, proving (7).


## 5. Retaining marked corners

Take the good Pasches with at least one marked block. Count all twelve square corners of each, using their two actual matchings even at uncovered opposite pairs. Let $b_c,b_u$ count corners with neither incident block marked, according as the opposite pair is covered or uncovered. Let $C_{\mathcal M}$ count block and outside point incidences with all three square types present in the ambient system and at least one incident matching edge at the outside point marked. As in [Pasch holes (8)](pasch-holes.md),
$$
                 3n_3\le3C_{\mathcal M}+b_c,\qquad
                 b_c+b_u=2\sum_{j=1}^4\binom{4-j}2p_j,
$$
where $p_j$ denotes the selected counts. Let $F_{-,\mathcal M}$ count six-line copies hitting the marks. At most $3F_{-,\mathcal M}$ hit Pasches were removed.

In $R_t$ keep the edges at $t$ supplied by the $r$ uncovered opposite pairs of the selected Pasches, each at weight one if either incident block at $t$ is marked and **two thirds** if neither is marked. There is no ambiguity since the pair of labels and $t$ specify a unique alternating square whenever one exists. Then
$$
                      n^3 x=8r-\tfrac23 b_u .                      \tag{9}
$$
Positive violations in (5) require all three local edges and at least one marked incidence, and are bounded by one. Thus $\alpha$ is at most the ordered marked triangle density in the local intercalate graphs on the symmetric partial Latin table. No local cut or edge deletion is needed in this step.

Let $W_g=\sum_{j\ge1}(26-\binom{4-j}2)p_j$. Double (4) with the $2Z'$ refinement and use (9) to get
$$
     24 W_g+4Z'+\tfrac43 b_u
                    \le30M-10L+16n^3x+36C_{\mathcal M}.
$$
Indeed $128r=16n^3x+(32/3)b_u$, fitting the cost $12b_u$ together with the displayed positive remainder. Also $30M/n^3=5(1-u-1/n)(1-3/n)$ and $10L/n^3=5((1-1/n)u-A)$. Since $u\le1-1/n$, the correction in their difference relative to $5(1-u)-5(u-A)$ is nonpositive. This gives the finite bound
$$
  \frac{24W+4Z'+(4/3)b_u}{n^3}
    \le\frac{16}{3}+32\sqrt{\alpha/3}
                +\frac{36C_{\mathcal M}+1872F_{-,\mathcal M}}{n^3}. \tag{10}
$$
In a fixed-palette counterexample sequence with subcubic monochromatic count, [Fano roots §§1,7,12](fano-roots.md) and [local triangles §6](../local-triangles.md) give $\alpha=o(1)$ and $C_{\mathcal M}+F_{-,\mathcal M}=o(n^3)$. This contradicts (2). Taking all blocks as marks proves (1). The asymptotic implication uses removal as in the two cited notes.


## 6. A variance term

A small improvement to the **error** in (10) helps analyze the case of near equality. With $V=\mathbb E_a(d_a-1/9)^2$ subtract $(27/49)V$ from the right sides of both (5) and (10).

Indeed replace $27/32$ by $81/98$ on the right of (8). When $D\ge3/2$, the two bounds for $S$ give $S\le 2D^2/3$, so the variance term alone is at least $(81/49)(1-1/(3D))^2\ge1$. For $D\le3/2$ and $2m+D>1$ it suffices to show
$$
          (2m+D-1)S\le(162/49)m(D-1/3)^2 .
$$
For $k=m/D\le1/3$ use $S\le2mD$ and
$$
 \tfrac{81}{49}(D-1/3)^2-((5/3)D-1)D
                       =(3-2D)(9+D)/147\ge0.                       \tag{11}
$$
For $1/3\le k\le1/2$ and $S\le D(D-m)$ it suffices to bound $D f_k(D)$ by $(81/49)(D-1/3)^2$, where
$$
                 f_k(D)=\frac{((2k+1)D-1)(1-k)}{2k}.
$$
At $D=5/6$ we have $f_k(5/6)\le7/18$ since after multiplying the difference by $2k$ it is $(3k-1)(10k-3)/18$. The slope is at most $5/3$ by $(3k-1)(2k+3)\ge0$. For $D\ge5/6$ use (11). For $0\le D\le5/6$ interpolate from $f_k(0)\le-1/2$, giving $f_k(D)\le(16/15)D-1/2$. Now $(81/49)(D-1/3)^2-D((16/15)D-1/2)$ has positive leading coefficient and negative discriminant. This proves the claimed improvement to (8). The integrated coefficient in (6) becomes $81/49$, giving the stated subtraction since $27-16(81/49)=27/49$.

## 7. Near equality in the unmarked graph comparison

Suppose now that all blocks are coloured with a fixed palette giving subcubic monochromatic count, and $24P/n^3\to 8/39$. In this section take all good Pasches and use the actual unweighted $R_t$ of §5. We have
$$
    V=o(1),\quad T=o(1),\quad e=o(1),\quad
     u\to1/9,\quad A\to1/81,\quad x=8r/n^3\to7/81,\quad Z'=o(n^3).
                                                                    \tag{12}
$$
In fact (10) with §6 first gives $V=o(1)$ and the bound on $Z'$. All but $o(n)$ degrees are $1/9+o(1)$ in normalized units with a slow tolerance. Equality in (5) up to $o(1)$ is necessary by §5, so (3) and the limiting degree moments give $T-e=o(1)$. On triangles with all three degrees typical,
$$
        \sum_{i<j} e_{ij}\ge 1-D+m-\lambda\ge 2/3-o(1)-\lambda.
$$
Integrate **without** dividing by $m$. Each edge term is weighted by codegree at most $1/9+o(1)$, giving $(1/3+o(1))e\ge (2/3-o(1))T-o(1)$ since $\alpha=o(1)$. This proves $T+e=o(1)$ and the remaining limits follow.

Thus for all but $o(n^3)$ triples $a,b,t$ with $ab$ uncovered and $at,bt$ covered, the two involutions of $a,b$ interchange at $t$ in a selected Pasch. This follows directly from $e=o(1)$. In particular the row fraction on transpositions at a typical hole pair tends to $7/9$. No permutation completion on the other inputs is asserted.

## 8. Nearly closed restrictions

Write $S_w=N_H(w)$, the set of points not joined to $w$ by any block. The following consequences of (12) use the actual same host and colouring.

1. For all but $o(n)$ choices of $w$, $|S_w|=(1/9+o(1))n$, and the system induced on $S_w$ covers all but $o(n^2)$ of its pairs. Indeed the number of holes inside $S_w$ sums to $Tn^3/2=o(n^3)$ over $w$. If two points of a block are in $S_w$ and the third is outside, the flag at $w$ has exactly two letters missing. It cannot be on a triangle, so the number of such flags is at most $Z'=o(n^3)$. This proves the claim by averaging.
2. For all but $o(n^4)$ choices of $w,a,b,t$ with $a,b\in S_w$ and $t\notin S_w$, there is no alternating square of $a,b$ at $t$. Ignore $t=w$. Otherwise a square requires $at,bt$ covered. Since $aw,bw$ are holes and $tw$ is covered, (12) gives both $aw,bw$ as edges of the local graph $G_t$ except on $o(n^4)$ records. The edge $ab$ would complete a local triangle. Their total number is $o(n^4)$ by [local triangles](../local-triangles.md). Equivalently almost every Pasch with an opposite pair inside $S_w$ lies inside $S_w$, in this averaged normalization. Specifying an opposite pair and one further point recovers its Pasch.
3. For all but $o(n^3)$ pairs of a Pasch and an opposite pair in it, the two endpoints have only $o(n)$ common hole neighbours that fail to be common hole neighbours of **all six** points. Use part 2 and a union bound over the four other points, then Markov with a slow tolerance. In particular a typical Pasch with any uncovered opposite pair has only $o(n)$ common hole neighbours for **each** opposite pair. For the uncovered pair use $T=o(1)$ and at most $n$ choices per opposite pair, then apply the preceding comparison.


## 9. Checks and consequence

[DATA] [Incidence checker](check_fano_roots.py) on the 858 selections of the earlier tests now directly counts 1,164 missing incidences on triangles and 19,710 outside them, with 10,452 targets having one or two missing letters off triangles. It also checks the $2/3$ mark weighting and the two losses together. The [small-graph checker](check_pasch_holes.py) tests (5) for ordinary triangle-free subgraphs on all 33,867 graphs of orders up to six, checks the equality examples at orders 18, 36 and 72, and tests the baseline scalar inequality on 18,872 cases. These computations are not exhaustive over general fractional weights. [MissingIncidences.lean](MissingIncidences.lean) and [PaschInheritance.lean](PaschInheritance.lean) passed Lean 4.36 with only the permitted axioms. The 14 reductions include the discriminant, the improved slopes, the moment cancellation, the two target deficits combined and the limiting constants. The structural and removal steps are hand arguments.

The consequence of (12) for the complete-system problem is in [Pasch inheritance](pasch-inheritance.md). Partial-system saturation would imply saturation at $5/26$ for exact Steiner triple systems at the same fixed palette.

