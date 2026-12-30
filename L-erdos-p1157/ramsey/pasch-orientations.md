# Orienting the uncovered triples and pricing sparse points

[PROOF, provisional hand proof using the earlier Ramsey inputs] We improve the sufficient criterion of [Fano roots §10](fano-roots.md) in systems with nonuniform local Pasch counts. The same proof gives a three-role description at the $5/26$ threshold. The total-count result for unrestricted profiles is unchanged.

## 1. Statement

Take a Steiner triple system on $n>3$ points, $N=n(n-1)(n-3)$, an arbitrary marking of the blocks and a fixed palette on the marks. Call a Pasch hit if it contains any mark. As before put $W=23P_1+25P_2+26P_3+26P_4$. For each block $B=\{v,a,b\}$ let $D_B$ count hit Pasches containing $B$ and $R_{va}$ count hit Pasches with $v,a$ opposite. Define
$$
   \ell(v,B)=\left(1-\frac{4(D_B+R_{va}+R_{vb})}{n-3}\right)_+,
              \qquad L=\mathbb E_{v\in B}\ell(v,B),
$$
with the mean over the $n(n-1)/2$ incidences. The following is sufficient for $\Omega_{\epsilon,q}(n^3)$ monochromatic four-block sets on at most seven points, entirely in the marks,
$$
                         24W/N+3L\ge5+\epsilon.                     \tag{1}
$$
In particular let all blocks be marked, $p_0=24P/N$ and $p_v=4P_v/((n-1)(n-3))$ with $P_v$ the number of Pasches using point $v$. Then $\mathbb E_v p_v=p_0$. It suffices that
$$
                 26p_0+3\mathbb E_v (1-6p_v)_+\ge5+\epsilon.        \tag{2}
$$
Indeed at $v$ the sum of $D_B$ over its blocks is $2P_v$ and that of $R_{va}+R_{vb}$ is $P_v$. Apply Jensen. Thus if a fraction $\delta$ of points have $p_v\le 1/6-\gamma$, it suffices to exceed $5/26-9\delta\gamma/13$ by fixed positive slack. In a hypothetical failure with $p_0\to5/26$ all but $o(n)$ points must have $p_v\ge1/6-o(1)$.

## 2. A directed graph on each free triple

Select any family of $p$ good Pasches as in [Fano roots §9](fano-roots.md). A free triple is a non-block three-point set not contained in the six points of any selected Pasch. The number of free triples is
$$
                         F=N/6-16p.
$$
This uses the disjointness of the 16 non-block triples per good Pasch from Fano roots §5. At each triple $i,j,k$, form the flag with outside point $i$ and block $\{j,k,j*k\}$. As before the graph on the three letters of this block joins pairs giving a selected square through $i$ in the outside graph.

A triple is free exactly when that flag has no selected triangle and no selected square on $j,k$. Indeed if $j,k$ are together in a block of a selected Pasch containing $i,j,k$ as points, the flag has that triangle. Otherwise they are opposite and the square occurs. This applies at every choice of the outside point.

On a free triple put an arrow $i\to j$ if the flag with outside $i$ has a selected square on $k,j*k$, where $k$ is the remaining point. No reverse arrow is possible. In fact $k$ is a leaf of the selected square graph because the $j,k$ square is absent. Its target in Fano roots §9 is the flag with outside $j$, block $\{k,i,k*i\}$ and isolated letter $k$. The reverse arrow would involve this letter. These arrows are on the **free triple**, distinct from the arcs on the three letters of a target block in Fano roots §10.

Write $n_h$ for the flag counts off selected triangles in [Fano roots (15)](fano-roots.md). A flag with $h$ squares occurs in $3-h$ free triples, one per absent square pair. The outside point has outdegree $h$ in each. Consequently the sum of arrow counts on free triples is $2n_1+2n_2$ and the number of free triples with an outdegree-two point is $n_2$, since at most one such point is possible per triple. For $D_1,D_2$ of [Pasch inheritance §1](pasch-inheritance.md), with no holes, this gives
$$
     D_1=\sum_{\text{free }f}(3-\#\text{arrows on }f)=3n_0-n_2,
   \qquad D_2=3(F-n_2).                                             \tag{3}
$$
Indeed $3F=3n_0+2n_1+n_2$. Thus the second loss measures exactly the triples without a point of outdegree two.

## 3. Point and angle identities

For a fixed point $v$, count a missing orientation at $v$ each time the other two points of a free triple through $v$ have neither arrow between them. Let $d_v$ be this count. Then $\sum_v d_v=D_1$. With primes indicating selected Pasches, write $P'_v$ for their point count. Let $J_v$ count flags with $v$ a letter of degree two in the selected square graph (including three-edge graphs). Then
$$
             d_v=\frac{(n-1)(n-3)}2-12P'_v+2J_v.                    \tag{4}
$$
There are $(n-1)(n-3)/2$ non-block triples containing $v$, with eight removed per selected Pasch at $v$. The arrows between the other two points correspond bijectively to flags with $v$ a leaf, since its unique nonneighbour among the two other letters specifies the absent pair. The degree sum at $v$ in these graphs is $4P'_v$ by using its one opposite pair in each Pasch and all four square vertices. The number of leaves is $4P'_v-2J_v$. Subtraction proves (4).

Here is an independent interpretation. Take two blocks through $v$, say $B=\{v,a,b\}$ and $C=\{v,t,u\}$. The pair is an angle centred at $v$. Call the angle covered if one of the following holds for a selected Pasch.

* It contains both blocks.
* It contains $C$ and has $v$ opposite to $a$ or $b$.
* It contains $B$ and has $v$ opposite to $t$ or $u$.

Write $e_{vB}$ for the number of uncovered angles at $v$ using $B$. Then
$$
      d_v=2\sum_{B\ni v}e_{vB},\qquad
      e_{vB}\ge\left(\frac{n-3}{2}-2D'_B-2R'_{va}-2R'_{vb}\right)_+ .
                                                                    \tag{5}
$$
To verify the identity, the angle gives four triples by choosing one of $a,b$ and one of $t,u$ together with $v$. For example, $v,a,t$ is nonfree if a selected Pasch contains both blocks, contains $B$ with $t$ opposite $v$, or contains $C$ with $a$ opposite $v$. These exhaust the possibilities by inspecting the partners of $v$ in the Pasch. For a free triple the two potential arrows between $a,t$ correspond to the same last two conditions with $t$ replaced by $u$, or $a$ by $b$. Thus exactly the uncovered angles give missing orientations, four per angle. For the bound, the three types above give at most $D'_B$, $2(R'_{va}+R'_{vb})$ and $D'_B$ possibilities respectively. In the last type the opposite of $v$ in a Pasch through $B$ determines $C$. The angle may have more than one covering and no disjointness was used in this bound.

## 4. End of the comparison

Choose all good hit Pasches. Equation (5), using the possibly larger hit counts, gives
$$
                     D_1\ge (N/2)L.
$$
Keeping the two deficits in [Fano roots (22)–(23)](fano-roots.md) and using the same marked corner count gives
$$
      12 W+3D_1+2D_2\le
           5N/2+18C_{\mathcal M}+936F_{-,\mathcal M}.              \tag{6}
$$
Here $C_{\mathcal M}$ counts three-square flags with an incident mark and $F_{-,\mathcal M}$ counts hit six-line copies. For clarity the bound follows from $15N/6+18n_3-312p=3D_1+2D_2$ using $3n_3\le3C_{\mathcal M}+2\sum_j\binom{4-j}2p_j$ for the selected counts and at most $3F_{-,\mathcal M}$ removed hit Pasches. In a fixed-palette failure both exceptional terms are subcubic by Fano roots §§1,7. This proves (1).

## 5. The three roles at equality

Suppose all blocks are marked and $p_0\to 5/26$ in a fixed-palette failure. By (3),(6), all but $o(n^3)$ free triples are transitive tournaments. Name their vertices $s,x,y$ according to outdegrees $0,1,2$ respectively. For any saturated triple the flag with outside $x$ has isolated letter $s$ and edge on $y,Y$ where $Y=s*y$. The flag with outside $y$ has edges on $x,X$ and $s,X$ where $X=s*x$. The flag with outside $s$ has no selected square. In particular
$$
      (s,x,y)\longmapsto(s,x,Y)
$$
is a fixed-point-free pairing of these role assignments up to $o(n^3)$ exceptions. The new triple is free since its flag outside $x$ is unchanged and the $s,Y$ edge is absent there. At this flag the arrow from $x$ points to $s$, so a transitive tournament on the new triple must have the roles shown. Exceptional triples have bounded inverse multiplicity since $s,Y$ determine $y$. This transitivity refers to triples of ground points. It does not assert transitivity at every zero-square **target block**, where [Fano roots §11](fano-roots.md) allows cyclic tournaments.

More locally, let $u_v,v_v,w_v$ count zero-, one- and two-square flags with outside point $v$. In mean absolute error $o(n^2)$ over $v$, the three role counts at $v$ are $3u_v,2v_v,w_v$ respectively. The number of flags with $v$ as a leaf in a one-edge graph is $w_v+o(n^2)$ in this same sense. Indeed each such leaf gives one free triple with $v$ of outdegree two in the displayed roles, and conversely. Likewise the number of one-edge flags with $v$ isolated is $(3/2)u_v+o(n^2)$, since each gives two free triples in which $v$ has outdegree zero. All these estimates retain the original point distribution.


## 6. Finite tests

[DATA] [Independent checker](check_pasch_orientations.py) uses 102 selections of good Pasches in Steiner systems on 13, 15 and 19 points. Across these selections it examined 24,416 free triples, 59,904 missing orientations, 9,492 incidences and 561 transitive tournaments. The paired transitive roles occurred four times counting both directions across the two selections of the 19-point example. In particular these checks are nonvacuous for the pairing of §5.

The first 100 selections, on the two smaller orders, produced no paired role assignments. For the last two we instead prescribed the pattern with $(s,x,X,y,Y)=(0,1,2,3,4)$, the $y,Y$ square through $x$, both $x,X$ squares through $y,Y$ and the $s,X$ square shared by $y,Y$. A finite exact cover of the remaining pairs produced the displayed system in the checker. The checker verifies the design, goodness and roles from the blocks, first selecting the four prescribed Pasches and then all good ones. This tests local realizability only.
