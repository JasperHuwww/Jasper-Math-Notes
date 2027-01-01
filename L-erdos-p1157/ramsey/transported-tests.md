# Arbitrary arm tests at all three pivots of one nearby law

[PROOF, provisional, priority independent review] We strengthen the law in [transported pairs](transported-pairs.md) or [ball prisms](ball-prisms.md) before rounding. This extends [balanced nearby](balanced-nearby.md) to all three pivots at half. The uniformity over tests concerns the fractional law. A finite list can be transferred to integral assignments.

## 1. A weighted cut estimate

Use the projections of $T'$ and the kernels of transported pairs §§3–5. At $b$ write $z_x$ for the mate of $x$ if present. For each block $A$ of first letters and each $b$ choose arbitrary functions $v_{A,b}(x)$ of modulus at most one, real. Then
$$
   \sum_{a,b}\left|\sum_{x:F(x,b)=1}
            K_X(a,x)v_{A(a),b}(x)g(a,z_x)\right|^2=o_*(n^2).       \tag{1}
$$
This is exactly the square calculation of transported pairs (8). When averaging within $A(a)$, the product of the two test factors is independent of the particular $a$ in that block. After replacing the two signs by the Gram entry take absolute values and bound both factors by one. The entire previous upper bound applies. In particular for arbitrary $u_b(a)$ of modulus at most one we have
$$
   \sup_{u,v}\left|\sum_{b,a,\ x:F(x,b)=1}
           u_b(a)K_X(a,x)v_{A(a),b}(x)g(a,z_x)\right|=o_*(n^2).   \tag{2}
$$
There is **no** occupancy requirement on $(a,b)$ in these assertions. In (2) we can insert one by incorporating $F(a,b)$ in $u_b(a)$.

## 2. Interchanging the two arms

Consider ordered distinct arms $(a,b,z_a),(x,b,z_x)$ on $T'$ with symmetric weights
$$
                               2K_X(a,x).
$$
Their total is $|T|+o_*(n^2)$ by (7) of transported pairs, after dropping the diagonal of cost $o(n^2)$. The triangle test $G(a,z_x)=1$ determines the third owner at this cross. Selecting the hits and doubling their weights gives the law (11) of that note up to $o_*(n^2)$ total absolute error, by transport and the tip exclusions. Thus the triangle distribution of these ordered arms differs from their symmetric distribution by $o_*(1)$ on products of any two individual arm tests of modulus at most one, even with the block dependence in (2). The same statement holds on every axis. This uses the unweighted total swap error of (6) in transported pairs to compare triangle masses.

We may include, as further factors in (2) with the occupancy requirement, the prescribed outcomes of comparisons $a<x$ and $z_a<z_x$, with independent strict orders chosen for each pivot $b$ and each block $A$ of the first arm. For the proof bin the occupied $a$ in $A$ at $b$ in each order (using $z_a$ in the second), into at most $l$ consecutive bins of sizes at most $\lceil |A|/l\rceil$. For a query $x$, comparisons are constant within those bins apart from at most one boundary bin in each order, even if $x$ is outside $A$. On every intersection of bins use an allowed product test in (2), allowing the query side to depend on $A,b$. For fixed $l$ there are only $l^2$ applications of (2). For each $b,x$ the total cost of the boundary letters across all $A$ is at most
$$
        2\left(1/l+1/\min_A |A|\right)\sum_a K_X(a,x).
$$
Indeed $K_X(a,x)$ is constant over $A$. The minimum size tends to infinity, and the column sums are at most one. Choose $l$ large before fixing the block errors. This proves the claimed extension. The symmetric reference law is invariant under reversal of the two arms. When using that symmetry with comparisons, the order itself should be held fixed under reversal, as when it depends only on the pivot.

In particular for arbitrary three linear orders the direction of each comparison between a meeting letter and its tip is fair up to $o_*(1)$. Any prescribed sign vector agrees in at least two coordinates with probability at least $1/4-o_*(1)$, by the first moment of its number of agreements. Also all three unsigned rank gaps can be required to exceed $c_\epsilon n/R$, at the cost of an arbitrarily small fixed TV change. On each axis at most $2\beta n/R$ other letters have rank gap at most $\beta n/R$ at a fixed letter. Each ordered comparison pair carries unnormalized mass at most $4n K_X(a,x)=O_\epsilon(R)$ by the determination of the triangle from one further letter, so the discarded mass is $O_\epsilon(\beta n^2)$. The orders may be chosen after the law. This does not prescribe which two directions agree.

## 3. Fixed tests on integral assignments

In either of the six-role settings of [Pasch extensions §1](pasch-extensions.md), fix finitely many $[-1,1]$-valued functions of a triangle and a desired error. We can choose either integral assignment so its empirical means agree with those of the input law up to this error. The same holds for any fixed list with tests on the round index, compared with the equally split law. The measures on the three rounds together have the original total mass.

Indeed discretize the tests on a sufficiently fine fixed grid and use the joint cells of the discretization. For each cell with scaled weight $w$ give it $\lceil w\rceil$ new vertices, skipping empty cells. Split every edge of that cell equally between these vertices, adjoining one of them to the edge. For cells of weight below a small fixed fraction of $n^2$ first discard those cells, losing as little mass as desired since their number is fixed. Each added vertex has degree $w/\lceil w\rceil$ and the total deficit is at most the number of cells. Trim old degrees at one before this construction, paying their positive excesses once. Codegrees between a new and an old vertex are then at most $1/\lceil w\rceil$, and the old pair bounds persist. Deleting heavy tips as in transported prisms §3 can also be done before discretization. Apply the small-codegree lemma at rank seven. Since only a small fraction of all new vertices may be missed, the sum of absolute deviations of chosen counts from the cell weights is small in $n^2$ units. Normalization and the discretization errors prove the claim.

The construction permits the same conclusion for $o(n^2)$ joint cells by first discarding cells of weight below a sufficiently large **fixed** constant, chosen from the finite codegree tolerance. One should bound the number of joint cells, not just the number of individual functions. No simultaneous approximation for arbitrary functions chosen after the integral selection follows.

## 4. Finite check

[DATA] [check_transported_pairs.py](check_transported_pairs.py) tests (1) with a nonconstant signed query depending on the root block, pivot and free matched letter. It checks the signed Gram expansion and the same absolute upper bound in all 3,264 orientations. The signed query changed the square in 2,042 cases. This is a finite identity check only.
