# A weighted prism test for six simultaneous injections

[PROOF, provisional, priority independent review] Use the ordinary octahedron count $\mathcal N$ of [eight fans §1](../eight-fans.md), repetitions included. In particular this is different from $N$, the number of four-sets on at most seven vertices. Write $\nu=\mathcal N/n^5$.

## 1. Conditional result

Assume [transported pairs (1)](transported-pairs.md) and in addition
$$
                              R^3\nu=o(1).                         \tag{1}
$$
Under these assumptions both integral assignments of [paired rounding §6](paired-rounding.md) hold with **all three hole roles simultaneously**. In the first assignment there are at least $|T|-\epsilon n^2$ triangles with no repetition in each of the six roles separately, missing at most $\epsilon n^2$ elements from each role. In the second, three rounds each cover all but $\epsilon n^2$ physical entries by disjoint triangles. For each of the three hole types, no hole is reused across the three rounds together and at most $\epsilon n^2$ holes are missed. In either version there are $\gg_\epsilon n/R$ batches with no triangle in two batches, with polylogarithmic comparison lengths and separate prohibitions as in transported pairs.

In particular $R^7=o(n)$ suffices for (1), since by the trace identity and matrix Cauchy
$$
                   \nu\le \sqrt{(R-1)/n}.
$$
With $K=\mathcal N/n^4$, the condition is $R^3 K=o(n)$, so $K^4=o(n)$ also suffices by $R\le1+K$. The assumption $R=o(n)$ alone gives no such conclusion by these estimates.

## 2. A finite inequality

Take any partial Latin table $T$. To each triangle
$$
                      (a,s,t),\quad (x,b,t),\quad (x,s,c)
$$
assign a mass $w_q\in[0,U(a,x)]$. Assume $U$ is nonnegative, row substochastic, and constant in the first variable over each class of a partition of the active first letters $a$, with zeros outside. Write $M=\max_{a,x}U(a,x)$, and $h$ for a lower bound on the sizes of these classes. Define
$$
             p(a,b,c)=\sum_{q\text{ at }(a,b,c)} w_q,\qquad
             P=\sum_{a,b,c}p(a,b,c)^2 .
$$
Then
$$
                   \boxed{P^2\le n^2(M^2/h)\mathcal N.}            \tag{2}
$$
One may discard arbitrary triangles in advance. The interpretation of the $(x,x')$ denominator below is the weight of all possible common first tips before testing the entries.

Use the matrices of [prism overlap §1](../prism-overlap.md). For $d=(s,j),e=(x,x'),v=(t,u)$ let $L_{de}$ indicate the existence of $(x,s,c),(x',j,c)$, let $V_{dv}$ indicate the existence of $(a,s,t),(a,j,u)$, and let $W_{ev}$ indicate the existence of $(x,b,t),(x',b,u)$. The shared letters $c,a,b$ are respectively determined. Put
$$
 D_e=\sum_a U(a,x)U(a,x'),\qquad
 \theta_{dev}=U(a,x)U(a,x')
$$
in the latter definition using the letter determined by $V_{dv}$, and zero when undefined. Then
$$
       \theta_{dev}\le M^2,\quad h\theta_{dev}\le D_e,\qquad
       \sum_{e,v}W_{ev}D_e\le n\sum_eD_e\le n^2 .
$$
For the second inequality every letter in the same class contributes equally to $D_e$. In the third, at most $n$ choices of $b$ are available, and summing $D_e$ gives the sum of squared row sums.

A pair at a common tip is determined by $d,e,v$. Hence by Cauchy with weight $D_e$, omitting zero denominators,
$$
 \begin{split}
 P^2
   &\le n^2\sum_{e,v:D_e>0}
         \frac{(\sum_d L_{de}V_{dv}\theta_{dev})^2}{D_e}\\
   &\le n^2(M^2/h)\sum_{e,v}\left(\sum_d L_{de}V_{dv}\right)^2 .
 \end{split}
$$
Indeed in each product of two terms bound one $\theta$ by $M^2$ and the other by $D_e/h$. The last sum is $\langle LL^\top,VV^\top\rangle\le\mathcal N$ by the two rectangle orderings of prism overlap (3). This proves (2). For $U\equiv1/n$ it recovers the unweighted estimate after rescaling. Just applying the maximum triangle weight twice to the unweighted prism estimate would require $R^4\nu=o(1)$ in the application.

## 3. Application

Use $U=K_X$ of transported pairs and one quarter of (11) there, allowing the final avoidance deletions. The diameter and support construction gives $M=O_\epsilon(R/n)$ and $1/h=O_\epsilon(R/n)$. Thus
$$
                       P/n^2=O_\epsilon(\sqrt{R^3\nu}).
$$
Restoring the constant factor and normalizing the probability law to mass $|T|$ changes the estimate only by a bounded factor. For any fixed $\beta>0$ the total weight on tips of scaled mass greater than $\beta$ is at most the scaled square sum divided by $\beta$, hence $o(n^2)$ by (1).

In either construction of paired rounding §6 include a third hole class. At any pair of distinct hole roles the two specified holes determine the whole tip when consistent, so its codegree is at most $\beta$ after the deletion. For the three-round variant the three possible copies together have the original mass at a fixed tip. An owner and a hole determine the triangle once the role is specified, by the table in that note or a permutation of the axes. All other codegrees are therefore $O_\epsilon(R/n)$, with the bounded multiplicity of role assignments in the three-round case. Choose $\beta$ smaller than the fixed codegree tolerance for the rank-six finite version of paired rounding §2. Choose the initial TV errors small enough in terms of its degree tolerance. The small-codegree conclusion gives the desired assignment. Each batch removes $O_\epsilon(nR)$ weight, so the same argument gives the claimed number of batches.

This reasoning also works under a small enough **constant** upper bound on $R^3\nu$ depending on the target tolerance and the preceding constants. We do not obtain a rate uniform in $\epsilon$.

## 4. Finite tests

[DATA] [check_transported_prisms.py](check_transported_prisms.py) compares independent multiplicity and two-rectangle enumerations in 1,094 weighted cases on 547 tables. It checks 11,640 row-pair denominators, including zeros. The three full binary addition tables of orders 2, 4 and 8 give equality in (2) with uniform $U$ when coincident slots are allowed.
