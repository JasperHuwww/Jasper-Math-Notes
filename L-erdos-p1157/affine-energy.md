# Affine matching energy and pencils

[PROOF, local draft, unrefereed] All products are compositions, with the rightmost map applied first. This note supplies an elementary inverse step for [affine lines](affine-lines.md).

## 1. Statement

Let $\mathcal A$ be a set of at most $q$ maps $x\mapsto ax+b$ with $a\ne0$ on $\mathbb F_q$. Write $\pi$ for the slope homomorphism, and put
$$
 E=\#\{A^{-1}B=C^{-1}D:A,B,C,D\in\mathcal A\},
 \qquad
 M=\#\{\pi(A^{-1}B)=\pi(C^{-1}D):A,B,C,D\in\mathcal A\}.
$$
If $M=o(q^{7/2})$ and $E=\Omega(q^3)$, then $\Omega(q)$ of the lines $y=A(x)$ pass through a single point. In particular this applies if every slope has multiplicity $o(\sqrt q)$. In the latter case the first three maps determine the slope of the fourth.

## 2. Obtaining a set with few quotients

Assume $E\ge\epsilon q^3$. For $g$ in the affine group let $r(g)$ count representations $A^{-1}B$. We have $\sum r\le q^2$ and $\max r\le q$. The set $D$ of quotients with at least $\epsilon q/2$ representations has size at most $2q/\epsilon$. In the bipartite graph on two copies of $\mathcal A$ joining $A,B$ when $A^{-1}B\in D$, there are at least $\epsilon q^2/2$ edges, by discarding the light terms of $\sum r^2$.

Here are details of the short path argument. Pad both parts to $q$ with isolated vertices. Write $d=\epsilon/2$. Sample a uniform right vertex, with left neighbourhood $N$. With probability at least $d/2$ we have $|N|\ge dq/2$. Call a left pair bad if it has fewer than $\lambda q$ common right neighbours, $\lambda=d^3/1024$. The expected number of ordered bad pairs in $N$ is at most $\lambda q^2$. There is a choice with the stated size and at most $4\lambda q^2/d\le |N|^2/64$ bad pairs. Remove from $N$ every vertex with more than $|N|/4$ bad partners in $N$, leaving $X$ of size $\Omega_\epsilon(q)$. Any $x,x'\in X$ admit at least $|N|/2$ middle vertices in $N$ good to both. Thus there are $\Omega_\epsilon(q^3)$ length-four walks joining them. Repetitions are permitted.

The four oriented quotients, always measured from left to right, determine the walk from $x$, and their alternating product is $x^{-1}x'$. For each distinct product take one pair of endpoints. Counting the resulting tuples in $D^4$ (Cartesian power) gives
$$
                         |X^{-1}X|=O_\epsilon(q).
$$

## 3. Popular products commute

By Cauchy the energy of $X^{-1}X$ is $\Omega_\epsilon(q^3)$. It equals the energy of $XX^{-1}$ by rearranging the equation. Let $B$ be the set of products $xy^{-1}$ with $x,y\in X$ having at least $c_\epsilon q$ representations, for a sufficiently small fixed $c_\epsilon>0$. As in §2, $|B|\gg_\epsilon q$, $B=B^{-1}$, and for each fixed $j$
$$
                              |B^j|=O_{\epsilon,j}(q).
$$
Indeed, for each product choose one expression $b_1\cdots b_j$ and vary independently its $j$ representations $b_i=x_i y_i^{-1}$. The tuples
$$
         (x_1,y_1^{-1}x_2,\ldots,y_{j-1}^{-1}x_j,y_j)
$$
are distinct for this expression by successive recovery, determine the product, and number $O_{\epsilon,j}(q^{j+1})$ in total.

There are $\gg_\epsilon q^2$ ordered pairs realizing $B$. Their slope quotients have sum of squared counts at most $M$, since slope inversion preserves equality. Thus $|\pi B|\gg_\epsilon q^4/M\gg\sqrt q$, with ratio tending to infinity. A nontrivial commutator would be a nonzero translation in $B^4$. Conjugating by $B$ puts at least $|\pi B|$ distinct translations in $B^6$. Multiplying them by representatives of the slopes in $B$ gives at least $|\pi B|^2$ distinct elements of $B^7$, impossible. Hence $B$ commutes.

An element of $B$ of slope different from one has a unique fixed point $v$ and every element of $B$ fixes it. For the $\gg_\epsilon q^2$ pairs with $xy^{-1}\in B$ this says $x^{-1}(v)=y^{-1}(v)$. One fibre has size $\gg_\epsilon q$, giving the required pencil.
