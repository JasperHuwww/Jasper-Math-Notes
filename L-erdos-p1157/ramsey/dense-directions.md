# A finite collision bound on any set of Latin directions

[PROOF, local, for independent audit] This note uses the repeated letter from [signed paths](signed-paths.md). The count needs two exact collisions. The intercalate application uses the counting identities from [intercalate cube §5](../intercalate-cube.md) in the other thread.

## 1. Statement

Let $T,Y$ each have $n$ elements and let $H_a:T\to Y$, $a\in I$, be $r>0$ bijections with pairwise disjoint graphs. Give their edges arbitrary signs. A letter traverses its edge from either part, using the same sign both ways. Words are in traversal order. Write $s_v(w)$ for the product of signs along a word $w$ starting at $v$ and $L_{ab}t=H_b^{-1}H_a t$.

For ordered triples $t,a,b$ in $T\times I^2$ let $\Delta$ count the failures of $L_{ab}t=L_{ba}t$, and let $\eta$ count successes with $s_t(ab)=s_t(ba)$. Include the $nr$ trivial samples with $a=b$ in $\eta$. Then
$$
          \boxed{\Delta+\eta\ \ge\ r^4/(15 n).}                 \tag{1}
$$
In particular the fraction of failures of an unsigned return or an odd sign on that return is at least $(r/n)^2/15$. The same counts apply starting on $Y$. Indeed nontrivial returns are four-cycles with edges alternating between the two directions. Each has four ordered samples on each side, with the same parity. The trivial samples also agree.

## 2. Two collisions

Count tuples $t,a,b,c,d,i,j,k$ satisfying
$$
            L_{ab}t=L_{cd}t,\qquad L_{ij}t=L_{ak}t .           \tag{2}
$$
Let $N_{tz}$ count two-letter words starting at $t$ and ending at $z$. For fixed $t,a$, let $Q_{ta}$ count triples $b,c,d$ satisfying the first equality. This is also the number of $i,j,k$ satisfying the second equality. Thus the number of tuples is
$$
  W=\sum_{t,a}Q_{ta}^2\ \ge\ \frac{(\sum_{t,z}N_{tz}^2)^2}{nr}
       \ \ge\ \frac{r^7}n,
$$
by Cauchy–Schwarz and $\sum_{t,z}N_{tz}=nr^2$.

At any starting point call a swap of two letters good if it preserves the unsigned endpoint and changes the sign. Its effect on the sign persists through any suffix. Apply the following swaps at $t$ for each of the initial words $abij,cdij,abak,cdak$:
$$
          uvwx,\quad uwvx,\quad wuvx,\quad wuxv,\quad wxuv.
$$
Only for $abak$ omit the second swap, which would exchange the same two copies of $a$. This leaves fifteen tests. Accidental equality of other indices needs no exclusion. A tested swap of equal letters always fails.

If every test succeeds, put $P(z)=s_z(ab)s_z(cd)$. By the first equality of (2) we have $s_t(abij)s_t(cdij)=P(t)$ and likewise with $ak$ in place of $ij$. Now move both prefixes as displayed and cancel the two identical prefix signs in each product. The two results are
$$
             P(L_{ij}t)=P(t),\qquad P(L_{ak}t)=-P(t).
$$
They contradict the second equality of (2).

## 3. Multiplicities

For the four initial words the following projections of (2) have the indicated fibre bounds. Use uniqueness of a missing letter at any prescribed step with given endpoints.

| word | coordinates retained | free choices | recovered |
|---|---|---|---|
| $abij$ | $t,a,b,i,j$ | $c$ | $d,k$ |
| $cdij$ | $t,c,d,i,j$ | $a$ | $b,k$ |
| $abak$ | $t,a,b,k$ | $c,i$ | $d,j$ |
| $cdak$ | $t,c,d,a,k$ | $i$ | $b,j$ |

In each retained list a tested pair uses two distinct formal variables. Fix their values and the starting point of that swap. Once the other retained letters are chosen, inversion of the entire prefix determines $t$, even if the prefix repeats a tested letter. Hence each failing triple has at most $r^3$ preimages per test. We obtain $W\le15r^3(\Delta+\eta)$, proving (1).

## 4. Consequences in a full host

For a full Latin square of order $n$ with any two-colouring, let $M_\ell$ be the probability of a monochromatic ordered box rooted in part $\ell$, including repeated edges. For any choice of $r$ directions in one part put $\alpha=r/n$ and $\delta_I=\Delta/(nr^2)$. The even returns of those directions are a subset of the full even returns. By [line powers §1](../line-powers.md), the probability $B_\ell$ that the two matched signs agree and the two crosses agree is at most $2M_\ell$. An even nontrivial return has this property in at least one orientation, with all four orderings, and the trivial ordered samples are covered as well. Hence
$$
      2\sum_\ell M_\ell \ \ge\ \eta/n^3
               \ \ge\ \alpha^4/15-\alpha^2\delta_I .         \tag{3}
$$
The number of unordered monochromatic configurations on at most seven vertices is at least $n^3(\sum_\ell M_\ell-3/n)/12$. Indeed there are at most six choices of the unordered pair of matched edges from a four-set and two orders of each, with the common vertex unique. In particular a positive limiting fraction of directions with vanishing nonreturn fraction among them suffices, even if the rest of the directions are unrestricted.

For one marked subset of density $1/2+o(1)$ and $o(n^3)$ marked configurations, write $\delta$ for the **full** nonreturn fraction. By [intercalate cube §5](../intercalate-cube.md), the full even-return fraction is at most $\delta/3+o(1)$. In detail, returns with two or four red edges have negligible mass by the red angle rule. On nontrivial returns, if $q_j$ counts the mass with $j$ reds, the mass of three input edges with no reds is $q_0+q_1/4$, and that with one red is $3q_1/4+q_2/2$. By cut counting these are at most $1/8+o(1)$ and at least $3/8-\delta-o(1)$ respectively. This gives the stated bound on $q_0$. With $r=n$, (1) now implies
$$
                     \delta\ \ge\ 1/20-o(1).
$$
Consequently if $\limsup\delta<1/20$ there exist fixed $\epsilon,c>0$ such that all sufficiently large hosts in the sequence have at least $cn^3$ marked configurations in every subset of density at least $1/2-\epsilon$. Otherwise take a diagonal sequence with density at least $1/2-o(1)$ and $o(n^3)$ configurations, and apply the [half cap](../half-cap.md). This uses a full host of the same order and imposes no assumptions on how it is coloured outside the subset. No general strict half gap is inferred.

## 5. A stronger bound for a full set of directions

For $r=n$ put $q=1-(\Delta+\eta)/n^3$, the proportion of odd returns. Then
$$
                 \boxed{2q^4+2q^2-q\le 2.}                       \tag{4}
$$
In particular $(\Delta+\eta)/n^3\ge 1-q_* = 0.10383922457\ldots$, where $q_*$ is the root of equality in $[1/2,1]$. The polynomial is strictly increasing there. In §4 this improves the single-colour threshold to $\limsup\delta<3(1-q_*)/4=0.07787941843\ldots$, and for two colours gives $2\sum M_\ell\ge 1-q_*-\delta$.

Fix the ordered letters $a,b,c,d$. Let $x,y$ denote the fractions of all $T$ starts at which $ab,cd$ have the same unsigned endpoint and the sign of the comparison is $+1,-1$ respectively. Define $u,v$ in the same way for $Y$ starts. Write $\sum$ for the sum over all four letters. Then
$$
                \sum(x+y)=\sum(u+v)=n^3
$$
since a start and any three of the letters determine the fourth uniquely. Pointwise
$$
    2(xu+yv)+\min(x,v)+\min(y,u)\le x+y+u+v .                     \tag{5}
$$
Indeed put $s=x+y,h=u+v,D=x-y,E=u-v$. The sum of the minima is at most $(s+h-|D+E|)/2$. Use $s+h\ge 2sh$ and $|D+E|\ge2DE$ since both absolute values are at most one.

Start at an exact $T$ collision
$$
            p=H_a t,\quad p'=H_c t,\quad H_b z=p,\quad H_d z=p'.
$$
The parameters $t,p,z,p'$ are arbitrary independent vertices for uniform collision sampling. Move a letter $i$ across both words $abi,cdi$ to the front, first swapping with the second letter, then with the first. Four good swaps imply an exact collision at $H_i t$ with unchanged comparison sign. If $i=a$ and the swap of the two literal copies of $a$ is omitted, the three remaining good swaps imply a collision with the **opposite** comparison sign.

For fixed $i$ let $G_i$ be the graph on $T,Y$ retaining edges whose letter makes a good swap with $i$ at that edge. This property is invariant under crossing the edge or the $i$-edge, since it is an odd intercalate. Write $q_i$ for the density of $G_i$. For independent uniform $i$ the four good tests mean that all four edges on $t,p,z,p'$ are in $G_i$. Thus by two applications of Cauchy–Schwarz and convexity their success probability is at least $\mathbb E_i q_i^4\ge q^4$. But $H_i t$ is uniform on $Y$ even conditional on the collision data, so this same probability is at most
$$
                       \sum(xu+yv)/n^3 .
$$

In the second experiment $i=a$ is prescribed, so the target vertex $p$ is **not** conditionally uniform. For each quadruple the map $t\mapsto H_a t$ is injective, so the three-test success probability is at most
$$
                  \sum\big(\min(x,v)+\min(y,u)\big)/n^3.
$$
For the lower bound condition instead on $a$. Then $t,z,p'$ are independently uniform, and $p=H_a t$. Identifying $Y$ with $T$ via $H_a$, the graph $G_a$ becomes a symmetric zero-diagonal matrix $C$. Its symmetry follows from the same odd intercalate. The remaining three tests require the three edges of a triangle on $t,z,H_a^{-1}p'$ in $C$. Its ordered density is at least $2q_a^2-q_a$. Indeed the normalized common degree of two adjacent vertices is at least the sum of their normalized degrees minus one. Average against adjacency and apply Cauchy–Schwarz to the degree sequence. After averaging over $a$ this gives at least $2q^2-q$. The three tests here are not the density of an unconstrained path of length three. Combining the two experiments by (5) proves (4).
