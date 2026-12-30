# Full signed moments on robustly connected test patterns

[PROOF, provisional hand proof] The starting point is the BES session's [ambient moments §§1–4](../ambient-moments.md), in particular the positive host test (7). The argument below filters its signed expansion **before** the singular value estimate. It works at the original square shape with distinct tuples. It avoids both vertex doubling and padding. No upper bound on the resulting host spectra is asserted.

## 1. Statement

Use $A\subseteq T$, density $\delta\in(0,1/2]$, and the vanishing count in [ambient moments §1](../ambient-moments.md). Let $W=W^T_{k,k}$, $p\ge2$ fixed, $0<r<\delta/(1-\delta)$, $t=r^{p-1}$, $b=1+tr=1+r^p$. Use the sign test $S$, the constant $c>0$ and the subsequence furnished there. For $D\subseteq[k]\times[k]$ let $u_D=\prod_{ij\in D} S(x_i,y_j)$. Use $D^t$ on the other side. The conventions on the two sides can both be with or both be without replacement, always for $n\to\infty$ at fixed $k$ first.

There exist constants $\rho,\zeta>0$ and families $\mathcal G_k$ of labelled bipartite graphs on $k+k$ vertices, depending only on $b$, such that:

* Each vertex of each $D\in\mathcal G_k$ has degree $>\rho k$. Every two opposite sets of sizes at least $\rho k/2$ have at least $\zeta k^2$ edges between them. In particular removing any $\le\rho k/4$ vertices still leaves a connected graph.
* We have the signed bound
$$
 \liminf_n\ \sum_{D\in\mathcal G_k}(-t)^{|D|}
       \langle u_D,W u_{D^t}\rangle
       \ \ge\ (1-o_k(1))c^{2k} b^{k^2}.                            \tag{1}
$$
* For the projections and the discarded operators of §5, including the identity projections and zero discarded operator, the following bound holds:
$$
 \liminf_n\ \sum_{j\le 2^{k^2}}
      \sigma_j\big(\Pi_{\rm in} W\Pi_{\rm out}-R_k\big)^p
          \ \ge\ (1-o_k(1))c^{2kp} b^{k^2}.                        \tag{2}
$$

The form with small removals of vertices matters because it gives small pairing even with a split chosen after seeing a bounded fraction of the coordinates. The projection in the distinct case is onto the space with all one-coordinate conditional means zero, conditional on the other variables. It is not assumed to be a product of commuting projections.

## 2. A positive estimate for prescribing missing edges

Work first with replacement at fixed label $s$. All integrals use the full uniform denominators. The two sides of the matching domain carry subprobability measures by restriction, with a copy for every vertex, including isolated vertices. Let
$$
        K(x,y)=1-tS(x,y)S(T_s(x,y))\ge0
$$
on the domain, with $T_s$ the simultaneous move in ambient moments. Write $Z$ for the integral of the product of $K$ on the entire $k$ by $k$ board. Expanding it using $K=1+(K-1)$ writes it as a sum of signed numbers $z_D$ for the edge sets $D$. For any subset $J$ of board positions,
$$
  0\le \sum_{D:D\cap J=\varnothing}z_D
       =\int \prod_{ij\notin J} K(x_i,y_j)
       \le Z^{1-|J|/k^2}.                                         \tag{3}
$$
Here $0^0=1$. The last step is the usual complete bipartite Hölder inequality. For an array of nonnegative functions $K_{ij}$, integrate all $y_j$ separately. Apply Hölder with exponent $k$ to the product over $j$ in the $x$ variables. In each resulting integral there are $k$ copies of the same column. Interchange the order of integration and do the same for the rows. The resulting bound is the product over $i,j$ of the full-board integral with all edges equal to $K_{ij}$, each to power $1/k^2$. Apply this to $K$ and $1$, the latter having full-board integral at most one. This proof includes subprobability domains.

Fix $1<b_0<b$, say $b_0=\sqrt b$. Put $M=\max(Z,b_0^{k^2})$. Any polynomial in the absent-edge indicators $q_e=1_{e\notin D}$, expanded in monomials with repetitions suppressed, has signed sum against $z_D$ bounded in absolute value by
$$
       M\sum_J |\text{coefficient}_J|\, b_0^{-|J|}.                \tag{4}
$$
One may use any expansion without collecting like terms. It is important that this estimates the signed sum, not a sum of the absolute values of its summands.

For comparison, connectivity alone follows by Möbius inversion on vertex partitions. A partition into blocks of sizes $(i_\ell,j_\ell)$ in the two parts specifies absence of every edge between blocks. Its coefficient for the connected sum is $(-1)^{l-1}(l-1)!$ for $l$ blocks, by inclusion over partitions of the connected components (equivalently the coefficients of $\log(\exp x)=x$). If the largest block has $2k-m$ vertices, then $\sum i_\ell j_\ell\le(2k-m)2k/4$. For $m\ge1$ the total absolute coefficient at that $m$ is at most $(2k)^{3m}$ by choosing the complement of a largest block, partitioning it and bounding the factorial. Equation (4) makes the nontrivial contributions $o_k(M)$. Below we impose more robust conditions.

## 3. Degree and rectangle constraints

Use $\lambda=b_0^{-1/3}<1$. We will give each edge at most three charges. For any list of $N$ bits $q_i$, the indicator that at least $m$ bits are one is
$$
 \sum_{j=m}^N (-1)^{j-m}\binom{j-1}{m-1}
         \sum_{|J|=j}\prod_{i\in J}q_i .                           \tag{5}
$$
Indeed expand by the exact set of ones, or use $\sum_{l=m}^j(-1)^{j-l}\binom jl=(-1)^{j-m}\binom{j-1}{m-1}$.

**Degree.** Take a sufficiently small fixed $\rho\in(0,1/4)$. On a single row or column the bad event has $N=k,m=k-\lfloor\rho k\rfloor$ with bits denoting missing edges. The sum of absolute coefficients weighted by $\lambda^j$ is bounded by
$$
             (k+1)\exp(2kH(\rho))\,\lambda^{(1-\rho)k}
                            \le e^{-c_1 k}                        \tag{6}
$$
for large $k$, using the binary entropy in natural units. Indeed $k-j,j-m\le\rho k$ in the two binomial coefficients. Such $\rho,c_1>0$ exist by taking $\rho$ small.

**Tiles.** Fix a large integer $l$ depending only on $\rho,\lambda$. Put $a=(\rho/4)^{2l}$ and $\theta=a/8$. For large $k$ there are $N\gg_l k^2$ pairwise edge-disjoint products of $l$ rows and $l$ columns such that any two opposite sets of sizes at least $\rho k/2$ contain at least $2\theta N$ whole products. Here and below a tile is just such a product.

To see this take $N_0=\lfloor\beta k^2\rfloor$ independent uniform tiles. Each specified pair of sets contains a sample with probability at least $a$ for large $k$, by sequential exposure. The probability of fewer than $aN_0/2$ hits is at most $\exp(-aN_0/8)$ by the binomial tail bound. Sum over at most $4^k$ pairs. The expected number of intersecting unordered pairs of tiles is at most $N_0^2 l^4/(2k^2)$, by the expected number of common edges. Choose $\beta>0$ so small that this is at most $aN_0/16$. With positive probability one can discard at most $aN_0/4$ samples to leave pairwise edge-disjoint tiles and all the stated lower bounds with $N$ the remaining number.

Use (5) with $m=\lceil\theta N\rceil$ on the bits indicating that a tile is empty of present edges. Each is a product of $l^2$ absent-edge bits, so the sum of absolute coefficients with cost $\lambda$ per edge is at most
$$
 \sum_{j\ge m}\binom Nj 2^j\lambda^{l^2 j}
       \le\sum_{j\ge m}(2e\lambda^{l^2}/\theta)^j
       \le e^{-c_2 k^2} .                                         \tag{7}
$$
Choose $l$ first to make the geometric ratio less than $1/2$. This is possible since $\log(1/\theta)=O_\rho(l)$. The surviving patterns have fewer than $\theta N$ empty tiles. Every indicated pair of sets has at least $\theta N$ edges since the tiles are disjoint.

**Product.** Multiply the good indicators, each one minus its bad polynomial, for all rows, all columns and the tile test. Each edge occurs in at most one factor of each kind. For a monomial whose factor sets have total size $d'$ and union $J$, $d'\le3|J|$, so $b_0^{-|J|}\le\lambda^{d'}$. The cost in (4) from every choice other than the constant term is at most
$$
                     (1+e^{-c_1 k})^{2k}(1+e^{-c_2 k^2})-1=o_k(1).
$$
This defines $\mathcal G_k$ as asserted. After deleting $\le\rho k/4$ vertices every surviving component has more than $\rho k/2$ vertices on **each** side by the degree bound. Two components would contradict the rectangle bound. The proof for all sufficiently large $k$ is all that will be needed.

## 4. Averaging over the host

Equations (3)–(7) show at each label
$$
          \sum_{D\in\mathcal G_k} z_D
             \ge (1-\epsilon_k)Z-\epsilon_k b_0^{k^2},
             \qquad \epsilon_k=o_k(1).
$$
The mean of $Z$ is at least $c^{2k}b^{k^2}-o_n(1)$ for fixed $k$ by [ambient moments §4](../ambient-moments.md). The term $b_0^{k^2}=o_k(c^{2k}b^{k^2})$. Averaging each signed summand gives exactly the corresponding term of (1) with replacement, since a defined move is required on the whole array even for an isolated vertex. Passing to the distinct convention changes each term by $o_n(1)$ at fixed $k$ by boundedness of the tests at this fixed shape. No simultaneous growth of $k$ and $n$ has been used. This proves (1).

## 5. Conditional splits and projections

For a fixed $k$ and all $D\in\mathcal G_k$, the tests $u_D$ have vanishing inner product with all the following functions of norm at most one. Expose a prescribed subset of at most $\rho k/4$ variables. At each value of the exposed variables, partition the remaining variables into two nonempty groups and take a product of functions on the two groups. The partition and factors may depend on the exposed values. For distinct tuples we require a uniform bound on the product of the **conditional** $L^2$ norms of the two factors, with each norm on its own group of distinct draws excluding the exposed values. For independent draws the joint norm bound alone suffices, by normalization and Cauchy over the exposed variables.

Indeed at every exposure there is a tested edge crossing the remaining partition. All other factors of $u_D$ read at most one of those two endpoints. For factors bounded by one, freeze the other variables and apply $\|S\|_{\rm cut}=o(1)$ uniformly, with a constant allowed to depend on $k,r$. Excluding coincidences with already exposed values or among the samples changes a bounded integral by $o_n(1)$. For separate $L^2$ units truncate at a large fixed level and use $L^1$ tail bounds. In the distinct convention one can integrate independently on the two groups and condition on no further coincidences at a cost factor $1+O_k(1/n)$ for nonnegative errors. There are finitely many possible splits at fixed shape, and no union over exposed values is needed.

Let $R_k$ be a sum of boundedly many operators of bounded norm (bounds may depend on $k$), each with range or adjoint range spanned by a bounded orthonormal list of functions of the preceding form. The pairing of $R_k$ against any tested pair is $o_n(1)$, by the projection estimate on the indicated side. This uses a bound on the number of directions before taking $n\to\infty$.

On either side take $\Pi$ to be the identity or the orthogonal projection onto functions with mean zero in each variable given all the others. All tested functions have distance $o_n(1)$ to that subspace. With replacement this follows from commuting mean subtractions. Here is a separate argument on **distinct tuples**.

Let $q$ have the required distinct coordinates in each part. Draw an auxiliary tuple $q'$ uniformly subject to the combined list being distinct in each part. This is possible for $n\ge 2k$. For $U$ a set of positions let $q[U]$ replace those positions by the corresponding entries of $q'$. Define
$$
      Df(q)=\mathbb E\left[\sum_{U\subseteq[2k]}(-1)^{|U|}f(q[U])
                                              \ \middle|\ q\right].
$$
This has exactly zero conditional mean in each position. Given the rest of $q$, swapping that position between $q$ and $q'$ preserves the joint law and negates the sum. For nonempty $U$, the conditional average of $f(q[U])$ differs by $O_k(\|f\|_\infty/n)$ from the ordinary conditional mean given just $q$ outside $U$, by the additional exclusions of at most $k$ old entries per part. For $f=u_D$ this ordinary mean is $o_n(1)$ in $L^2$, by averaging out one variable first. For example its one-coordinate mean has vanishing $L^1$ by testing against its sign on the remaining variables using the split estimate, and is bounded at fixed shape. Thus $Df=f+o_{L^2}(1)$ and the best approximation by $\Pi f$ is at least as accurate. This proves the claimed projection statement without any tuple padding or assertions about restricted spectra.

## 6. The rate

The two test maps on the full edge-set basis have operator norm $\le 1+o_n(1)$ at fixed shape by [ambient moments (4)](../ambient-moments.md). This persists on the selected subfamily. In (1) replace $W$ by $\Pi_{\rm in}W\Pi_{\rm out}-R_k$ with $o_n(1)$ loss by §5 and contraction of $W$. Apply the singular value trace inequality to the compressed matrix with signed diagonal weights and then Hölder with dual exponent $p'=p/(p-1)$. The sum of the $p'$ powers of absolute weights is at most
$$
                  (1+t^{p'})^{k^2}=b^{k^2}.
$$
Each compressed singular value is bounded by the corresponding singular value of the tested operator times $1+o_n(1)$, by rank approximation on either side. Taking the $p$-th power gives (2). The error tending to zero with $k$ is taken after the limit inferior in $n$. The same proof applies to the constant-cut endpoint in ambient moments §5 with its stated prefactor.

In the half-density constant-cut case one can also take $p=1,t=1$ directly in (1), with $b=2$ and $c=1/2$. Bounding the signed diagonal weight matrix by one gives the retained trace sum at least $(1-o_k(1))2^{k^2-2k}$. No upper estimate or universal density gap follows from these necessary conditions alone.
