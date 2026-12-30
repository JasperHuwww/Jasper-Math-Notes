# Arbitrary partial triple systems and a sharp graph inequality for missing pairs

[PROOF, provisional hand proof using partite removal] Let $P$ count the Pasches of a linear triple system on $n$ points. For any fixed $\epsilon>0$ the condition
$$
                       \frac{24P}{n^3}\ge\frac{119}{572}+\epsilon       \tag{1}
$$
suffices for $\Omega_{\epsilon,q}(n^3)$ monochromatic four-block sets on at most seven points in every fixed $q$-colouring of all its blocks. There is no assumption on completion or the density of covered pairs. For a full STS the stronger $5/26$ bound holds by [Fano roots §10](fano-roots.md). For (1) the graph estimate below is sharp as a separate inequality, with no extremal construction claimed for triple systems.

## 1. A graph bound

Let $H$ be a simple graph on $n$ vertices. For each vertex $t$ let $R_t$ be **any triangle-free subgraph** of $H$ supported on the nonneighbours of $t$ in $H$. Here $t$ itself is allowed. Set $u=\mathbb E_{a,b} H(a,b)$ and $x=\mathbb E_{t,a,b}R_t(a,b)$, all variables uniform with replacement. Then
$$
                         5(1-u)+11x\le119/22.                        \tag{2}
$$
For equality one may take any triangle-free regular graph of degree $3n/22$, with $R_t$ the entire permitted subgraph. For instance use $n=22$ and parts indexed by the residues modulo 11, joining each left residue to its three right translates by $0,1,2$. Equal blow-ups preserve the graph calculation.

Write $d_a=\mathbb E_t H(a,t)$ and $c_{ab}=\mathbb E_t H(a,t)H(b,t)$. Put $A=\mathbb E_a d_a^2$, $T=\mathbb E_{a,b}H(a,b)c_{ab}$ and
$$
     e_{ab}=\mathbb E_t(1-H(a,t))(1-H(b,t))(1-R_t(a,b)),
            \qquad e=\mathbb E_{a,b}H(a,b)e_{ab}.
$$
By expansion,
$$
                       x=u-2A+T-e.                                 \tag{3}
$$
With $b_0=3/22$ it is enough to show
$$
                    T-e\le2\mathbb E_a(d_a-b_0)^2,                 \tag{4}
$$
as substitution in (3) cancels the degree terms in (2). For the equality example $T=e=0$ and all degrees equal $b_0$.

## 2. A charge on each triangle

On an ordered triangle of $H$ name the positions $1,2,3$ and abbreviate their normalized degrees by $d_i$ and codegrees by $c_{ij}$. Write
$$
       D=d_1+d_2+d_3,\quad m=\max_{i<j}c_{ij},\quad
       S=\sum_{i\ne j}d_i c_{ij}.
$$
All these quantities are positive. Since $R_t$ contains no triangle, at least one of the three edges is missing in $R_t$ whenever $t$ is a nonneighbour of all three vertices. The probability of that event is at least $1-D+m$ by taking the union of the two neighbourhoods of maximum overlap first. Hence
$$
                     e_{12}+e_{13}+e_{23}\ge 1-D+m.
$$
We will prove
$$
          1-\frac{e_{12}+e_{13}+e_{23}}{3m}
           \le\frac13\sum_{i\ne j}\frac{(d_i-b_0)^2}{d_i c_{ij}}. \tag{5}
$$
Integrate (5) over triples with the triangle indicator in the full denominator. Each left-hand error contributes at most $e/3$ by $m\ge c_{ij}$ and the count of third vertices. Each right-hand term contributes at most $\mathbb E(d_a-b_0)^2/3$ since the count of third vertices cancels $c_{ij}$ and the fraction of possible neighbours of the first vertex is $d_i$. Edges of zero codegree are not used in this integral. This proves (4).

## 3. Scalar verification

By weighted Cauchy the sum on the right of (5) before division by three is at least $4(D-3b_0)^2/S$. Thus it is enough to have
$$
                    (2m+D-1)S\le4m(D-9/22)^2 .                    \tag{6}
$$
If the left factor is nonpositive, this is automatic. Otherwise set $k=m/D$, so $0<k\le1/2$. Always $S\le2mD$. When $k\ge1/3$, renumber with $m=c_{12}$. Then $d_3\le D-2m$ and
$$
    S\le m(D-d_3)+d_3(D+d_3)
      \le mD+(D-2m)(2D-3m)\le D(D-m).
$$
The last difference in the direction left minus right is $(D-2m)(D-3m)\le0$.

For $k\le1/3$ it therefore suffices that
$$
             ((5/3)D-1)D \le 2(D-9/22)^2,
$$
which follows by completing the square at $D=21/22$. For $1/3\le k\le1/2$ it suffices to check
$$
          4k(D-9/22)^2-((2k+1)D-1)(1-k)D\ge0 .
$$
The leading coefficient in $D$ is $3k+2k^2-1>0$. With $b=9/22$ the discriminant is
$$
              (1-k)\big((1-k)-16kb+16kb^2(2k+1)\big)<0,
$$
since the last factor is convex in $k$ with endpoint values $-10/363$ and $-23/242$. This proves (6) and hence (2).

## 4. Application to the partial system

Suppose along a sequence some fixed finite palette admits only $o(n^3)$ monochromatic outputs. Then [Fano roots §§1,7,12](fano-roots.md) give $F_-+C=o(n^3)$ and also $\sum_t\#K_3(G_t)=o(n^4)$ for the local intercalate graphs on the symmetric partial Latin table. The latter follows **directly** from [local triangles](../local-triangles.md), not from the bound on $C$ alone. Delete a total of $o(n^3)$ edges from the graphs $G_t$ to make each triangle-free, using triangle removal on each typical $t$ and deleting everything on the exceptional $o(n)$ vertices. To justify the total, for any fixed tolerance the exceptional fraction tends to zero, then let the tolerance decrease slowly. The removal input may again be taken from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on three copies of the vertex set.

Take $H$ to be the **uncovered** pairs of the triple system and $R_t$ the intersection of the cleaned $G_t$ with $H$. A local edge $ac$ requires both $a,t$ and $c,t$ covered, so the support condition of §1 holds. Every uncovered opposite pair of a good Pasch supplies four such local edges before deletion, one per square vertex, or eight with ordered labels. For fixed $t,a,c$ the actual alternating square, when present, is unique by linearity. Therefore the $r$ in [Fano roots (23)](fano-roots.md) satisfies
$$
                     8r/n^3\le x+o(1).
$$
Use all blocks as marks. Since $6|\mathcal B|=n(n-1)-u n^2$, that inequality gives
$$
     26\cdot\frac{24P}{n^3}
             \le5(1-u)+11x+o(1)\le119/22+o(1),
$$
contradicting (1). As usual the uniform positive lower constant follows by taking a sequence if the assertion fails. In particular (1) applies to any marked subfamily **whose own Pasches** satisfy (1). The coefficient $119/572$ does not apply here to ambient Pasches merely touching the marks.

## 5. Checks

[Lean 4.36](PaschHoles.lean) checks both polynomial cases in §3, the large-overlap degree sum estimate, the cancellation in (4) and the final constant using only the permitted axioms. The graph charge, weighted Cauchy, and transfer through the local triangles theorem are hand proofs.


[DATA] [Checker](check_pasch_holes.py) passed all 33,867 labelled simple graphs on one to six vertices, computing 202,013 maxima over local triangle-free subgraphs by branching over the edges of a present triangle. It also checked 18,872 scalar cases and the equality construction at orders 22, 44 and 88.

## 6. Retaining the same marked weights in partial systems

The following strengthens the direct subfamily application after (1). For $P_k$ counting ambient Pasches with exactly $k$ marked blocks as in [Fano roots §§8–10](fano-roots.md), it suffices to have
$$
      \frac{24}{n^3}\big(23P_1+25P_2+26P_3+26P_4\big)
                           \ge119/22+\epsilon.                     \tag{7}
$$
In a full STS the right side is instead $5+\epsilon$ up to the denominator correction there.

Suppose a fixed colouring on the marks has only subcubic monochromatic count. Select the good Pasches with at least one mark as in Fano roots §9, using $p_k,p,r,M,n_3$ there. Count all twelve square corners of each selected Pasch, now including those based on an **uncovered** opposite pair. A square on the two matchings still exists at each of its four points even when the pair of its colours has no block. Let $b_c,b_u$ count corners with neither incident block marked, separated according as the opposite pair is covered or uncovered. The same count as in Fano roots §8 gives
$$
      b_c+b_u=2\sum_{k\ge1}\binom{4-k}2p_k,\qquad
      n_3\le C_{\mathcal M}+b_c/3.                                 \tag{8}
$$

For each $t$, mark vertex $a$ of $G_t$ if the block containing $a,t$ exists and is marked. There are $o(n^4)$ triangles touching a mark in these graphs in total by [local triangles §6](../local-triangles.md) and the unordered transfer in Fano roots §7. Clean only these triangles with a total of $o(n^3)$ edge deletions. To see this, for each typical $t$ apply triangle removal to three copies of the vertex set restricting the first to marked vertices, with isolated padding. Delete the underlying edges in the original graph. On atypical $t$ delete everything, as in §4. Every original triangle touching a mark was represented in this test.

Intersect with $H$ and retain the local edges supplied by selected Pasches on uncovered opposite pairs. Each such edge comes from a unique square at its specified point. Keep **all** edges touching a marked vertex. On the other vertices keep just the edges crossing a cut retaining at least half the edges there, which exists by averaging. This cannot create triangles, and those without marks are now excluded by the cut. For the resulting triangle-free $R_t$ of §1, counting ordered edges gives
$$
                       8r\le xn^3+b_u+o(n^3).                       \tag{9}
$$
Indeed $b_u$ counts unordered edges before cleaning with neither endpoint marked, and we lose at most half of these after cleaning, then double the loss for the two orders.

Divide Fano roots (22) by twelve and use (8)–(9), with $C_{\mathcal M}=o(n^3)$, to obtain
$$
      26p\le \tfrac54 M+\tfrac{11}{24}xn^3
               +\tfrac12 b_c+\tfrac{11}{24}b_u+o(n^3).
$$
Since $11/24<1/2$, the two error terms are at most $\sum_k\binom{4-k}2p_k$ together. We have removed only $o(n^3)$ hit Pasches, since $F_{-,\mathcal M}=o(n^3)$ by Fano roots §1. Moving the errors to the left and multiplying by $24/n^3$ gives at most $5(1-u)+11x+o(1)$ for the left side in (7), a contradiction by (2). The cut is applied after cleaning marked triangles and acts only within the unmarked vertices. Taking an arbitrary cut of all local edges would lose the required coefficients.


[CHECK] The sixth scalar result in [PaschHoles.lean](PaschHoles.lean) verifies the two corner costs together. [The incidence checker](check_fano_roots.py) separately verifies the covered and uncovered counts in (8) and uniqueness of the uncovered pair-edge records on its 286 tests.

