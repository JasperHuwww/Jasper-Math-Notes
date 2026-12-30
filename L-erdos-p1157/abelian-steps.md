# Adding the square counts over abelian subgroups

[PROOF, local draft, unrefereed] This closes the projected pencil case of [projected lines](projected-lines.md) at cubic scale. The starting point is the finite abelian square count used in [neighbour octahedra §4](neighbour-octahedra.md).

## 1. Square steps and their distribution

Let $G$ have order $N\to\infty$ and let $F\subset G^2$ have density at least $\delta>0$. Use the group table $L(x,y)=yx^{-1}$. On an ordered box with equal antidiagonal letters we can write the four positions as
$$
          (x,y),\quad (x,yg^{-1}),\quad (xg,y),\quad (xg,yg^{-1}).
                                                                  \tag{1}
$$
In fact the two antidiagonal letters are $yg^{-1}x^{-1}$ and the rows determine $g$ uniquely. The two diagonal letters coincide exactly for $g^2=1$. The product table in the other convention is obtained by elementary relabellings and transposition.

For $g\in G$ let $B(g)$ be the fraction of $x,y$ for which (1) lies in $F$. For **every** abelian subgroup $H$,
$$
                    |H|^{-1}\sum_{g\in H}B(g)\ge c_\delta>0.    \tag{2}
$$
Indeed, partition both inputs into left cosets $x_0 H,y_0 H$. A fraction at least $\delta/2$ of the blocks have density at least $\delta/2$. In each such block write $x=x_0 u,\ y=y_0 v$. In additive notation on $H$, the positions are $(u,v),(u,v-g),(u+g,v),(u+g,v-g)$. They have positive density in $(u,v,g)$ by the finite abelian square count. This bound includes $g=0$ and applies also at bounded order by reducing the constant. More explicitly, on four independent variables $s_{00},s_{10},s_{01},s_{11}$ take
$$
 u=-s_{10}-s_{11},\quad v=s_{01}+s_{11},\quad g=\sum_{\alpha,\beta}s_{\alpha\beta}.
$$
The test at $(u+\alpha g,v-\beta g)$ omits $s_{\alpha\beta}$. At $g=0$ we have at least $(\delta/2)|H|^3$ face-disjoint tetrahedra since any three variables fix the fourth and all four tests coincide. Partite tetrahedron removal gives $\gg_\delta |H|^4$ tetrahedra. Each triple $(u,v,g)$ has $|H|$ preimages. This proves (2) with the same removal input as in the cited note.

Suppose $H$ is sampled according to any probability law on abelian subgroups, and then $g$ is sampled uniformly in $H$. Write $p$ for the resulting step law. It suffices that
$$
       \lim_{A\to\infty}\limsup_N \sum_{g:p(g)>A/N}p(g)=0.      \tag{3}
$$
Indeed by (2), $\sum p(g)B(g)\ge c_\delta$. Discard the tail at a fixed large $A$ and then the identity, which costs at most $A/N$ if still present. We have $\sum_{g\ne1} B(g)\gg_\delta N$, giving $\Omega(N^3)$ nontrivial ordered boxes. Constants can also depend on the tail bound. For exactly seven vertices it suffices additionally that $\Pr_p(g^2=1)=o(1)$. In particular a family of abelian subgroups of common size $h\to\infty$, pairwise intersecting only in the identity and of total size $\Omega(N)$, suffices for the first conclusion. One may simply sum (2) in this case, subtracting at most one per subgroup.

## 2. Scalar affine groups

Take
$$
       G=W\rtimes K^\times,\qquad
       (a,B)(r,X)=(ar,B+aX),
$$
where $K=\mathbb F_q$, $q\to\infty$, and $W$ is any finite $K$-vector space. For each $z\in W$ let
$$
                 H_z=\{(a,(1-a)z):a\in K^\times\}.
$$
It is the subgroup of scalar affine maps fixing $z$, isomorphic to $K^\times$. For $z\ne z'$ the two subgroups meet only at the identity, since a nonidentity member has a unique fixed point. There are $|W|$ subgroups each of order $q-1$, so the sum of their sizes is $N$. Each contains at most two elements squaring to the identity. Consequently
$$
      \sum_{g:g^2\ne1} B(g)
       \ \ge\ |W|\big((q-1)c_\delta-2\big)
       \ \ge\ c_\delta N/2
$$
for all sufficiently large $q$. Overlap of the **cosets** from different subgroups causes no loss because (1) recovers the step before any subgroup is counted.

Thus every positive-density piece on this group has $\Omega_\delta(N^3)$ boxes on exactly seven vertices, uniformly even in the dimension of $W$. In [projected lines §3](projected-lines.md) the group order is $(q-1)q^{d-1}\sim n$ and the table is exactly $yx^{-1}$ on its piece. This removes the loss of $q$ from counting only the abelian normal subgroup and proves the full cubic conclusion for all the vector families there.

## 3. More general actions and a limit

The same argument applies to a finite group $W$ with an abelian group $H$ acting by automorphisms, $|H|\to\infty$. Use the conjugates of $H$ by the elements of $W$ in $W\rtimes H$. At a fixed $a\in H$, each element of the form $z a z^{-1}$ has exactly $|\operatorname{Fix}_W(a)|$ preimages, by the coset description of the fibres of conjugation. With uniform $z,a$, the step mass there is $|\operatorname{Fix}_W(a)|/(|H||W|)$. Its projection to $H$ is $a$, so (3) is exactly tightness in probability of $|\operatorname{Fix}_W(a)|$ for uniform $a\in H$. If the proportion of elements squaring to one in $H$ tends to zero, the exact seven-vertex conclusion also follows.

Condition (3) is not automatic. For $G=G_0^k$ with a fixed nonabelian group of order $b$ and largest abelian subgroup size $a<b$, every such step law has expected fraction of identity coordinates at least $1/a$, by projecting the random subgroup onto each coordinate. Under uniform measure that fraction tends in probability to $1/b$. Condition (3) would give the same convergence in probability and hence of expectations for the step law, impossible. This is a limitation of the criterion only.
