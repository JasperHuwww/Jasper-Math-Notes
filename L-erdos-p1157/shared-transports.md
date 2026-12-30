# Simultaneous transport of labelled diagrams

[PROOF, provisional hand proof] Use the hypotheses of [word repetitions §1](word-repetitions.md). Thus the table is in the half regime, $N=O(n^2)$ and the symmetric simple label graph satisfies $\mathbb E DK_3=o(1)$. Write $(x,b,z)$ for a real cell. We study the measure with denominator $n^3$ on
$$
          \mathcal I=\{(x,b,z,h):(x,b,z)\in E,\ D(b,h)=1\}.
$$
All coordinate sets have size $n$. In this note the auxiliary table has **bounded pair loads**, possibly larger than one. Its triples need not be real cells.

## 1. One table for every common neighbour

For any fixed $\eta>0$, all sufficiently large orders admit a subset $\mathcal I_0$ missing at most $\eta n^3$ incidences of $\mathcal I$, and maps
$$
          x\longmapsto t=\Phi_h x,\qquad
          z\longmapsto y=\Psi_h z
$$
on the used inputs, agreeing with the actual $h$ matching and inverse wherever defined there. Write
$$
      \mathcal T=\{(y,b,t):(x,b,z,h)\in\mathcal I_0\}.
$$
Each of the following relations has at most $K=K(\eta)$ third coordinates given **any two**:
$$
           (x,h,t),\qquad (y,h,z),\qquad (y,b,t)\in\mathcal T.    \tag{1}
$$
The first two use just the retained evaluations. The same relations will serve for all the diagrams below.

Peel to a sufficiently small fixed minimum nonzero degree and use the simultaneous choices of [word repetitions §2](word-repetitions.md). Write $X_y=g(y,\cdot), Z_t=g(\cdot,t)$, and use distance in normalized $L^1$, allowing either overall sign, in the next comparisons. The two swaps in (4) there, on the real cell, give
$$
             X_y\simeq \pm X_{\Psi_b t},\qquad
             Z_t\simeq \pm Z_{\Phi_b y}.                           \tag{2}
$$
For the first apply $W_h V_b$ and $-W_b V_h$ to $X_x$. The real image under $b$ is $Z_z$ up to vanishing error. The second follows by applying $V_h W_b$ and $-V_b W_h$ to $Z_z$. The laws of $(b,x,h)$ and $(b,z,h)$ are subuniform. The laws of $(b,t),(b,y)$ are uniformly integrable by the input bounds after dropping the actual cell restriction. Substituting on an error with the fresh $h$ or $b$ can be charged before reinstating the restrictions, by the image integrability of the maps. Hence (2) holds in full mean on $\mathcal I$ after peeling.

Discard exceptional evaluations of $(h,x),(h,z),(b,t),(b,y)$ with a sufficiently small fixed allowance as in word repetitions. Require all four vertices $y,t,\Psi_b t,\Phi_b y$ to have typical degree and double-positive cost at most $C n$ in the appropriate orientation. The lost mass can be made arbitrarily small at fixed large $C$ by the quadratic hypothesis and the image integrability, iterated for the latter two vertices. Require both distances in (2) to be at most $1/100$. These choices fit within the allowance $\eta$. At fixed $(b,t)$ the row packing of [neighbour paths §2](neighbour-paths.md) applied to (2) leaves boundedly many $y$, and dually at fixed $(b,y)$ there are boundedly many $t$. At fixed $(y,t)$ the same row packing bounds the list of $\Psi_b t$, each giving boundedly many $b$ by the evaluation loads. This proves (1).

In the special case where both $h$ incidences are real we may additionally require that $(y,b,t)$ be a hole triple of linear multiplicity formed by
$$
                   (y,h,z),\quad (x,b,z),\quad (x,h,t).
$$
Indeed $G(y,t)=0$ except for double positives at $h$. Then $F(y,b)=H(b,t)=0$ by the two remaining flips, with negligible exceptions. These triangles have a key in each of their interior angles. The multiplicity assertion, counting only $D$-representations, follows from [word repetitions (2)](word-repetitions.md) with a small fixed cutoff. This restriction is optional and is imposed only on the indicated branch.

## 2. Simultaneous lists

A diagram is a finite collection of typed triples $(x,b,z)$ on formal row, label and symbol vertices. Specify a seed consisting of one row vertex and $s$ label vertices. Require that all vertices can be recovered successively by adjoining the third vertex of a triple after its other two are known. Additional triples may check consistency. Start at a symbol instead by transposing. Vertices of a given type need not be assigned distinct values. In particular a connected bipartite graph on rows and symbols with a different formal label on each edge qualifies by seeding the labels of a spanning tree. One may also reuse the same label along several edges and seed just that one value.

Fix the values of the seed labels, collectively denoted $u$. A lift consists of an actual assignment and a single $h$ adjacent to **every** label. Call it clean if all the incidences are in $\mathcal I_0$. Its image records the entire diagram, replacing every row by its $\Phi_h$ image, every symbol by its $\Psi_h$ image, and keeping all labels. In particular the image omits $h$. With $j$ the number of vertices recovered after the seed, we have the following finite assertions.

1. At most $n K^j$ clean images are possible for this $u$. There are $n$ choices of the starting image. Each new value has at most $K$ choices by (1), with the two vertex types interchanged.
2. In a single image, any specified $h$ or any specified original row or symbol value at one prescribed vertex has at most $K$ lifts. For $h$ use (1) at the root then recover the actual diagram. For a vertex value the corresponding image bounds the choices of $h$. Once all labels are known, one original vertex determines all other row and symbol vertices by actual matchings, since the row-symbol graph is connected by the recovery rule.
3. If the lifts are arbitrarily filtered, the number in image classes of own size at most $\epsilon n$ is at most $\epsilon n^2 K^j$ for this $u$. Each larger class contains $\gg_{\epsilon,K,j,s} n$ lifts mutually disjoint in $h$ and on each of the two vertex parts across different lifts. Indeed remove at most $K(1+v^2)$ candidates after each choice, with $v$ the total number of row and symbol vertices. The same argument can avoid coincidences of $h$ with any of the fixed labels.
4. Among clean lifts requiring at least $\xi n$ choices of $h$ for their **individual original assignment**, at most $K^{j+1}/\xi$ different full label tuples occur for this $u$. Each tuple requires at least $\xi n/K$ distinct images by the first pair bound at the root. This is a joint list for all the nonseed labels. It does not result from separate lists of closing labels with potentially incompatible roots.

The fourth assertion holds for diagrams of any size with the stated dependence, using just the single incidence deletion in §1. The next assertions concerning lost mass are for fixed diagrams.

## 3. Weighted and dependent starts

Let $\pi$ be any probability law on $u$. Use $\pi$ times independent uniform counting on the actual root and $h$, then any restriction, even one depending on $u$, the whole actual diagram and $h$. An invalid assignment counts zero. Assume that for each used triple the marginal of $(x,b,z,h)$ under this subprobability is uniformly integrable relative to $\mathcal I$ with denominator $n^3$. For example, all labels may be seeded and correlated with each other, with bounded individual marginal densities under $\pi$. It suffices in this case that the starting vertex at each triple be subuniform conditional on the seed and $h$ before the last restriction.

Then for every $\epsilon$ tending to zero, all but vanishing mass belongs to classes with more than $\epsilon n$ different starting values giving the same **full label tuple** under the restriction. More precisely, for every prescribed fixed loss we can first fix the three bounded-load relations of §1 and then a constant $c>0$ so that outside the loss, each lift has at least $cn$ mutually disjoint partners of §2.3 with the very same transported image. For this, take the incidence tolerance sufficiently small by uniform integrability on the finitely many triples, and apply §2.3 for each $u$. The restriction can also be fractional by adjoining independent marks or by using the weighted sum in each image class. The same conclusion holds if the input law has uniformly integrable density relative to the stated seed-root-$h$ law, by truncation, provided the incidence hypothesis still holds.

In addition, outside any fixed loss there is a bounded list of full label tuples **per $u$** covering the remaining mass. Discard lifts whose original assignment has fewer than $\xi n$ clean choices of $h$, at cost at most $\xi$ before any density truncation. Then use §2.4. No lower bound is asserted at a specified exceptional seed.

For an ordinary fixed connected bipartite graph $J$ with $v$ vertices and an arbitrary joint mark $A$ on its actual embeddings, write $q_A(\mathbf b)$ for their number with a prescribed word on all edges and $w(\mathbf b)=|\bigcap_e D_{b_e}|/n$. Use full denominators and count assignments allowing repetitions. The uniform tree seeds and root give exactly the same measure as the original vertex choices by Latin uniqueness. The incidence condition is automatic. We obtain
$$
 \lim_{\epsilon\downarrow0}\limsup_n n^{-v}
       \sum_{q_A(\mathbf b)\le\epsilon n}q_A(\mathbf b)w(\mathbf b)=0. \tag{3}
$$
In particular $\sum q_A w\gg n^v$ implies $\sum q_A^l w\gg_l n^{v+l-1}$ for every fixed positive integer $l$. The same order holds requiring different copies to be disjoint in rows and symbols by greedy selection. The joint mark may even vary with $h$ if the sum and the multiplicity are computed **within each $h$ separately**, averaged over $h$. To verify this last formulation first use (3) for the full count $q$ without the mark. There are at most $n^{v-1}/\lambda$ words with $q>\lambda n$. At each $h$ the words among these with marked multiplicity at most $\epsilon n$ cost at most $(\epsilon/\lambda)n^v$. Send $\epsilon$ then $\lambda$ to zero.

Only the original incidence marginals were used. In particular no estimate on a single projected edge is being conditioned on the full tuple of labels.

## 4. A sign on the auxiliary triples

We may impose two further conditions with the same quantifiers as §1, increasing the initial accuracy if needed.

* Each $\theta\in\mathcal T$ receives at least $\kappa n$ incidences of $\mathcal I_0$ for some $\kappa>0$.
* There is one sign $\chi^*(\theta)$ such that for every retained incidence
$$
          \chi^*(\Psi_h z,b,\Phi_h x)=-\chi_Y(x,b,z),             \tag{4}
$$
where $\chi_Y$ is the sign of [universal switching (2)](universal-switching.md) for the actual host. We can require $\chi^*=\chi_Y$ on $\mathcal T\cap E$.

Indeed start within a smaller allowance. There are at most $K n^2$ target triples and at most $K n$ preimages of each since $h,t$ fix $x$ up to $K$ choices. For fixed $h$ split each coordinate map into at most $K$ partial injections by numbering preimages of each value. The resulting at most $K^2$ partial transpositions restricted to their actual outputs are negative moves. For any specified source and output triple there are at most $K$ choices of $h$. Thus the number of failures of the required sign on real outputs is $o(n^3)$, by (2) there, now using $O(n)$ moves with bounded arc loads.

On a pair of incidences at a common target, the map between their sources is positive, by going forward at $h$ and backward at $h'$. Split both maps as before. This gives $O_K(n^2)$ moves, with each arc used at most $K n$ times since choosing the first $h$ gives the target and then $h'$ has at most $K$ choices. Consequently at most $o(n^4)$ ordered pairs at common targets have different source signs. At a target with $a$ positive and $b'$ negative sources the minority is at most $\sqrt{a b'}$. Cauchy over the $O_K(n^2)$ targets makes total minority mass $o(n^3)$. Set $\chi^*$ to the negative majority on targets outside $E$, deleting the minority. On actual targets use the first test instead. Deleting all targets with fewer than $\kappa n$ remaining incidences costs at most $K\kappa n^3$, arbitrarily small. This proves both additions.

## 5. Even a single prescribed transformation

A signed transformation of triples keeps the label, and applies separate partial injections on rows and symbols, either preserving the two types (sign $+1$) or interchanging them (sign $-1$). The input triples may be restricted arbitrarily to a domain on which the resulting output triples belong to the stated relation. The domain need not itself be Latin. Then
$$
  \sup_{M:\,\mathcal T\to\mathcal T}
  \#\{\theta\in\operatorname{dom}M:
      \chi^*(M\theta)\ne \operatorname{sign}(M)\chi^*(\theta)\}
                           =o_{\eta}(n^2).                        \tag{5}
$$
This bound includes transformations for which the hit probability of an individual pair is one. The same holds for transformations between $\mathcal T$ and $E$ in either direction, using the corresponding two signs.

Indeed lift a transformation on $\mathcal T$ at both ends by all incidence pairs as above, with the transformation inserted in the middle. Each violation costs at least $\kappa^2 n^2$ actual violations on $O_K(n^2)$ moves, since the two incidence maps have negative type and (4) holds on all incidences. Again a prescribed actual arc is used at most $Kn$ times, by fixing $h$ first. Thus (2) of universal switching gives $o(n^4)$ actual violations, proving (5). For just one end use $\kappa n$ lifts with $O_K(n)$ moves of bounded loads and the sign change at that end. In the case of several allowed labels at the same pair of endpoints, the actual input still fixes its label and hence the lifted triple. This is sufficient for the arc accounting.

There is an independent version on the original table which does not require the auxiliary construction. Suppose only $C_Y(E)=o(n^3)$ in the notation of universal switching. Take **any** sequence of single signed transformations $M:E\to E$ as above. Write $A$ for the set of its sign violations. Then
$$
             \sup_M\,\mathcal N_A=o(n^5),                         \tag{6}
$$
where $\mathcal N_A$ is the ordinary ordered octahedron count within $A$, using labels as entries. In fact (6) holds counting only the first corner of the first of the two rectangles in $A$, with the other seven cells anywhere in $E$.

To prove this, choose two real cells $(u,d,v),(u',d,v')$ with common label. There are at most $n^3$ choices. Use the positive coordinate maps $x\mapsto x'$ and $z\mapsto z'$ given by
$$
          L(x,v)=L(x',v'),\qquad L(u,z)=L(u',z'),
$$
where $L$ gives the entry in the row-symbol table. Require in addition $L(x,z)=L(x',z')$. We have parametrized the corresponding ordered pairs of rectangles. A specified input and output allow at most $n^2$ indices, since $u,v$ fix $u',v'$. The same bound holds on composing on the **input** side with $M^{-1}$ and restricting the uncomposed input to $A$. For each counted pair, either the original positive move violates the sign rule, or this composite does. Both families have $o(n^5)$ total violations by universal switching. This proves the stronger assertion, uniformly in $M$. By inversion we can also test the output violations instead.

In particular on the negligible-pair graph hypotheses, for every fixed $\delta>0$,
$$
  \sup_M n^{-2}\#\{(x,b,z)\in A:\ |D_b|\ge\delta n\}=o(1)          \tag{7}
$$
by [neighbour octahedra (2)](neighbour-octahedra.md). At the one-quarter endpoint the degree test can be removed entirely. This removes the exceptional-pair qualification of universal switching on this part of the host. It does not assert a common exceptional **cell set** working for all transformations.

[Scope] The lists in §2 refer to labelled diagrams, not to homomorphisms of a group. Specifying all labels in a row-symbol graph still leaves at most $n$ copies, even when there are many independent cycles. The argument does not give independent choices of roots around different cycles or a density bound uniform in their number.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_shared_transports.py) on 32 small tables include 8,757 lifted arcs, 71,239 common images, 76,882 root list tests and 52,263 repeated words. They check the finite loads and the charging of violations, allowing incomplete tables and extra evaluations in holes. The asymptotic sign and completion inputs are separate.
