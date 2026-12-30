# A pair of representations cannot give a high-multiplicity angle

[PROOF, provisional hand proof for independent audit] Assume half density and $N=o(n^3)$ as in [prism separation](prism-separation.md), with the angle flips and the three cut estimates from [half cap §7](../half-cap.md). There are three conclusions.

* At a fixed outer vertex, the two edges from a pair of representations of one missing triple form an angle. Almost no such angles, in units of $n^4$, complete to a triangle of linear multiplicity.
* Consequently the moment $P=n^{-4}\sum m^2$ is bounded away from $3/320$ on the lower side by §§5–6, improving [prism support (1)](prism-support.md).
* In every dense edge subset, every limiting distribution of the relative triangle multiplicity has positive mass at zero, even when measured in the whole host. See §4 for the quantifiers.

## 1. Two loads on an angle

Let an angle consist of $(x,j,t),(x,i,v)$ with $i\ne j$. Except for $o(n^3)$ choices, exactly one of $H(i,t),H(j,v)$ is one. Order the two edges so that $H(i,t)=1$, and put $a=T_i t$. The triangle
$$
                      (a,i,t),\quad (x,j,t),\quad (x,i,v)        \tag{1}
$$
has missing outer pairs at $(a,j,v)$ outside $o(n^3)$ exceptions, since each additional failed angle together with the occupied cross recovers the triangle. Denote the number of representations of that missing triple by $m(a,j,v)$, using all three-edge triangles of the form (1) with these outer vertices. The **first load** on the angle is this number, taken to be zero for an exceptional angle. It does not depend on the input order of the two edges.

The **second load** $b(x;j,i)$ counts ordered pairs of representations of a common missing triple in which the displayed edges are the two at the outer vertex $x$, in the given order. Thus we ask for
$$
   (x,j,t),(r,b,t),(r,j,c),\qquad
   (x,i,v),(s,b,v),(s,i,c),                                     \tag{2}
$$
with $(x,b,c)$ having three missing pairs. The letter $b$ in (2) is a label, while $b(x;j,i)$ denotes the load. This load is symmetric by exchanging the representations. It is at most $n$, since $b$ determines $r,s,c$. In particular exceptional angles cost $o(n^4)$ pairs and repetitions cost $O(n^3)$.

For any fixed $\epsilon,\gamma>0$ the number of good angles with
$$
                  m(a,j,v)\ge\epsilon n,\qquad
                  b(x;j,i)\ge\gamma n                            \tag{3}
$$
is $o(n^3)$. Equivalently for each fixed $\epsilon>0$ the sum of the second loads over angles of first load at least $\epsilon n$ is $o(n^4)$. This follows by sending $\gamma$ to zero after $n$ tends to infinity. The assertion holds in all three orientations.

## 2. Selecting one common neighbour and using triangle removal

Suppose (3) holds on $\Omega(n^3)$ angles on a subsequence. Continue to order each of them as in (1). At each fixed **ordered** $j,i$ define
$$
     D_{ji}=\{(r,s):P_j r=P_i s\}.
$$
Each side coordinate of a pair in $D_{ji}$ is injective there, and $|D_{ji}|\le n$. Select one uniform pair $(r,s)$ independently at each nonempty list. Mark the cell $(x,i)$ at $j$ if (3) holds and the selected pair witnesses (2), where $t=P_j x,v=P_i x$. Every angle in the contrary family has marking probability at least $\gamma$ since $r,s$ determine $c,b$. Thus the expected number of marks is $\Omega(n^3)$.

For fixed $j$, the angles (1) at marked cells give matchings of pairs $(x,i)$ indexed by their roots $(a,j,v)$. A fixed $x$ gives $t$ and hence $i$ within a root. A fixed $i$ gives $t=P_i a$ and then $x$. Distinct matchings have disjoint edges, since $x,j,i$ recover the root. The number of indices is at most $n/\epsilon$ for this $j$ by summing the unmarked multiplicities over these roots.

Form the graph with parts rows, labels $i$, and these indices. Include the marked cells as edges between the first two parts, joining each index to the endpoints of its marked matching. The marked edges give edge-disjoint triangles. With probability bounded below we have $\Omega(n^3)$ marks in total, hence $\Omega(n)$ choices of $j$ with $\Omega(n^2)$ marks each. Graph triangle removal at these $j$ gives $\Omega(n^4)$ total graph triangles in expectation.

Any such graph triangle $(p,i,(a,j,v))$ gives a pair of representations
$$
       (a,i,t),(x,j,t),(x,i,v),\qquad
       (a,l,u),(p,j,u),(p,l,v)
$$
by the two matching endpoints, and the marked cell $(p,i)$ supplies $(p,i,w)$. The ordered rectangle has entries $t,v;u,w$. It determines the graph triangle. By [prism separation (5)](prism-separation.md) only $o_\delta(n^4)$ of these have repetition $q_{tu}(v,w)\ge\delta n$ for any fixed $\delta>0$, even before marking.

For the other rectangles use the fact that $(x,i)$ and $(p,i)$ at $j$ received the **same** selected pair $(r,s)$. For clarity put
$$
 W_{tv}^{*}=\{(j,i):\exists x,\ P_j x=t,\ P_i x=v\},\qquad
 V_{tv}^{*}=\{(r,s):\exists b,\ P_b r=t,\ P_b s=v\}.
$$
Now $q=|W_{tv}^{*}\cap W_{uw}^{*}|$ and a joint witness must be in $V_{tv}^{*}\cap V_{uw}^{*}$. Write $q'$ for the latter size. At any contributing $j,i$ the probability of both marks is at most $q'/(\gamma n)$ since $|D_{ji}|\ge\gamma n$ by (3). Therefore the expected count of low-repetition graph triangles is bounded by
$$
      \frac1{\gamma n}\sum_{q<\delta n} q q'
                     \le\frac{\delta}{\gamma}n^4.
$$
Here $\sum q'\le n^4$ by summing squares of the list lengths at $(r,s)$, each at most $n$. Sending $\delta$ to zero contradicts the preceding lower bound. This proves §1. The proof does not assume saturation of any moment inequality.

## 3. The three roles of an actual edge

Fix $\epsilon>0$ and call a triangle high if its missing triple has at least $\epsilon n$ representations. For an actual edge $E=(x,j,t)$ write $\alpha_X(E)$ for the number of high triangles containing $E$ in which $x$ is outer. Define $\alpha_Y,\alpha_Z$ in the other two roles. For $X$ the remaining internal vertex is a row $r$ with $F(r,j)G(r,t)=1$ and it determines the triangle. Thus
$$
               \alpha_U(E)\le n/4+o(n)
$$
in mean positive-part error over actual edges for each $U$, by common-neighbour counting from the cuts and the injective projection of actual edges to any two parts. We may discard the $o(n^3)$ triangles having an exceptional angle in any orientation, paying $o(n^4)$ in ordered pairs, and take the role counts after this deletion.

At the pivot $x$ there are $\alpha_Y(E)+\alpha_Z(E)$ other edges which with $E$ give a retained high angle. Indeed $x$ is internal in precisely those two roles, and the orientation of a good angle is unique. Let $\mathcal L_E$ consist of the remaining edges through $x$, including $E$. Hence
$$
          |\mathcal L_E|=\deg(x)-\alpha_Y(E)-\alpha_Z(E).
$$
For each of the $\alpha_X(E)$ high representations through $E$ at $x$, consider its partners at the same outer triple $(x,b,c)$. By §1 we may require their edge through $x$ to lie in $\mathcal L_E$, at a total cost of $o_\epsilon(n^4)$. For each potential partner edge $(x,i,v)\in\mathcal L_E$ we must have $H(b,v)=1$ by (2). The map to $b$ on the first list is injective, since $E$ and $b$ recover $r$ from $t$ and then $c$. The partner edge gives $v$ injectively. With the root fixed the partner edge gives at most one partner. Thus the cut estimate on $H$ bounds the count at $E$ by $\alpha_X(E)|\mathcal L_E|/2+o(n^2)$ uniformly.

The total squared mass of low roots is at most $\epsilon n^4$ since $\sum m\le n^3$. Replacing $\deg(x)$ by $n/2$ in edge mean gives
$$
       P\le n^{-4}\sum_E\alpha_X(E)
         \left(\frac n4-\frac{\alpha_Y(E)+\alpha_Z(E)}2\right)
                            +\epsilon+o_\epsilon(1).             \tag{4}
$$
Average over all three choices of pivot part. Put $s_U=\min(1,4\alpha_U(E)/n)$. The truncation costs $o(1)$ in (4). Since
$$
       \sum_U s_U-\sum_{U<V}s_Us_V
                 =1-\prod_U s_U-\prod_U(1-s_U)\le1,
$$
the contribution per edge in the averaged bound is at most $n^2/48$ in total up to the stated errors. Using $|E_{\rm host}|=(1/2+o(1))n^2$ and then sending $\epsilon$ to zero gives
$$
                       \boxed{\quad P\le 1/96+o(1).\quad}         \tag{5}
$$


## 4. Every dense mark contains triangles with small host multiplicity

Suppose $D$ is a subset of the actual edges with $|D|\ge\alpha n^2$, for some fixed $\alpha>0$. Write $\mathcal T_D$ for the triangles with all three edges in $D$ and all outer pairs missing in the host. There are $\Omega_\alpha(n^3)$ such triangles. Use graph triangle removal on the three pair shadows of $D$, which have $|D|$ edge-disjoint triangles. Apart from $O(n^2)$ whole edges and $o(n^3)$ angle errors, the graph triangles give exactly the desired triples of edges.

We have, for **every fixed** $\lambda>0$,
$$
             \liminf_n n^{-3}
                  \#\{\tau\in\mathcal T_D:m(\tau)<\lambda n\}>0,  \tag{6}
$$
where $m(\tau)$ uses **all host edges**. More precisely, if for some fixed $\epsilon,\beta>0$ there are at least $\beta n^3$ members with $m\ge\epsilon n$, then the lower bound in (6) can be taken to depend only on $\epsilon,\beta$, uniformly after taking the lower limit for each $\lambda$. This gives positive mass at zero in every subsequential limit of the measure on $m/n$ from these lists. Uniformity over arbitrary oscillating sequences as $\lambda$ tends to zero is not assumed.

To prove the stronger assertion, retain just these high representations grouped by $(x,b,c)$. There are at most $n^2/\epsilon$ roots, hence by Cauchy their retained lists have squared mass at least $\epsilon\beta^2 n^4$. At each root the positions $(j,t)$ of $(x,j,t)$ in its representations form a matching in $H_D$, the label-symbol shadow of $D$. A pair $(j,t)$ determines $x$ and occurs on at most $n$ lists, by choosing $b$.

The sampled matching lemma of [marked octahedra §1](../marked-octahedra.md) gives $\Omega_{\epsilon,\beta}(n^4)$ ordered pairs on one list with $H_D(i,t)=1$, in the notation of (2). For an exact normalization match, duplicate each indexed list $n$ times, obtaining edge loads at most $n^2$ and squared mass at least $\epsilon\beta^2 n^5$. Apply that lemma and divide by $n$. The cross supplies the third edge of (1) **in the mark**. Failed outer holes, repeated edges and bad angles cost $o(n^4)$ as in §1. For each fixed $\lambda>0$, only $o_\lambda(n^4)$ pairs produce a triangle of host multiplicity at least $\lambda n$ by §1. Finally (1) fixes the two edges through $x$ so the number of partners producing this ordered triangle is at most $n$, by choosing $b$. This proves the claimed bound independent of $\lambda$.

For (6) alone, either at least half the triangles already have $m<\lambda n$, or use the argument with $\epsilon=\lambda$ on the other orders. For the assertion on a weak limit, either all its mass is at zero, or some fixed $\epsilon,\beta$ work on the convergent subsequence. In the latter case apply the stronger assertion on the closed intervals $[0,\lambda]$ and let $\lambda$ decrease.

In particular it is impossible that $n/m$ be tight in the host triangle occurrence law, or even in the occurrence law of any such dense mark. This is stronger than excluding any one fixed upper bound on the number of possible tips at a typical pair.

## 5. A joint inequality for the roles

The upper bound in §3 can be strengthened. Let $\mathbb E_E$ denote the uniform average over actual edges. Put $S=\sum_U s_U$ and $D=\sum_{U<V}(s_U-s_V)^2$, always at the same actual edge. Then for fixed $\epsilon$ as in §3,
$$
 96P\le \frac9{10}-\frac25\mathbb E_E(S-3/2)^2
                  +96\epsilon+o_\epsilon(1).
 \qquad\text{In particular}\qquad
             \boxed{\quad P\le 3/320+o(1).\quad}                  \tag{7}
$$

To see this, fix two roles, say $X,Y$. For each symbol $t$ take the actual edges at $t$ as the vertices of a directed graph. For $u=(x,j,t),v=(a,i,t)$ put
$$
     T(u,v)=2F(a,j),\qquad
     A(u,v)=2\,1_{\{\text{retained high triangle with }u
                           \text{ in role }X,\ v\text{ in role }Y\}} .
$$
Thus $0\le A\le T$, since the third edge uses $(a,j)$. Use independent uniform indices on this vertex set. For typical $t$, meaning all but $o(n)$ values after choosing a slow tolerance, its size is $n/2+o(n)$, and $T$ has cut discrepancy $o(1)$ from one uniformly by the two injections. The row mean $a_0(u)$ and column mean $b_0(v)$ of $A$ are exactly $2\alpha_X(u)/\deg(t)$ and $2\alpha_Y(v)/\deg(t)$. These differ from $s_X,s_Y$ by $o(1)$ in edge mean by §3.

For independent $u,v,z$ on this set put
$$
          C=\mathbb E A(u,v)A(u,z)A(z,v).
$$
Expanding the following nonnegative mean gives
$$
 \begin{split}
  0&\le \mathbb E A(u,v)(T-A)(u,z)(T-A)(z,v)\\
    &=\mathbb E a_0-\mathbb E a_0^2-\mathbb E b_0^2+C+o(1),\\
  C&\le\mathbb E T(u,v)A(u,z)A(z,v)
                 =\mathbb E a_0 b_0+o(1).
 \end{split}
$$
In each term an explicit $T$ can be replaced by one at a time by fixing the third index and using cut with two separate bounded weights. No regularity of $A$ is required. Since $\mathbb E a_0=\mathbb E b_0$, the resulting inequality gives, after averaging in $t$ with weight proportional to its degree,
$$
        3\mathbb E_E(s_X-s_Y)^2+
             \mathbb E_E(s_X+s_Y-1)^2\le 1+o(1).                 \tag{8}
$$
Permuting the parts gives the other two inequalities. Now
$$
 \begin{split}
 \sum_{U<V}(s_U+s_V-1)^2&=D/3+4(S-3/2)^2/3,\\
              S-\sum_{U<V}s_Us_V&=3/4+D/6-(S-3/2)^2/3.
 \end{split}
$$
Summing (8) gives $\mathbb E_E D\le9/10-(2/5)\mathbb E_E(S-3/2)^2+o(1)$. Substitution in the averaged bound (4) proves (7).

Two additional costs are visible if equality in (7) is considered with $\epsilon$ tending to zero sufficiently slowly. Apart from $o(n)$ pivot vertices in every orientation, both
$$
        \mathbb E A(u,v)(T-A)(u,z)(T-A)(z,v),\qquad
        \mathbb E (T-A)(u,v)A(u,z)A(z,v)
$$
must vanish in the limit. In other words, on almost every eligible transitive triangle in the directed graph, if the two consecutive arcs have the same high/low status, the shortcut has that status too. This statement refers only to the two-step tests at the given pivot.

## 6. Equality is impossible

In fact there exists an absolute $\eta>0$ such that
$$
                     \limsup P\le 3/320-\eta .                     \tag{9}
$$
It suffices to rule out a sequence with $P\to3/320$, since failure of a uniform gap would give such a sequence by choosing increasing orders with the half and subcubic errors tending to zero. No explicit value of $\eta$ is claimed.

Take the threshold $\epsilon$ tending to zero sufficiently slowly that the errors at fixed threshold in §§1–5 still tend to zero. In particular only $o(n^4)$ ordered pairs were lost by the angle exclusion in §3. Use only retained high triangles in the rest of the proof. Let $m_0$ at their roots count their retained representations, so $n^{-4}\sum m_0^2=P+o(1)$. Write
$$
                     t_U(E)=1-\tfrac12\sum_{V\ne U}s_V(E).
$$
We record the localized version of (4). In units of $n^3$ over retained triangles $\tau$ with edges $E_X,E_Y,E_Z$ in their respective roles,
$$
       n^{-3}\sum_\tau (4m_0(\tau)/n-t_U(E_U))_+=o(1).           \tag{10}
$$
Here $m_0(\tau)$ abbreviates the multiplicity at the outer triple of $\tau$. For $U=X$ fix $E$ and use just the roots where $m_0>|\mathcal L_E|/2$ in the cut argument of §3. Their $b$ labels still form an injective list. The total of $m_0-|\mathcal L_E|/2$ on that sublist is bounded by the cut error and the loss to forbidden partners. Sum over $E$, replace $2|\mathcal L_E|/n$ by $t_X(E)$ in edge mean, and use that no more than $n$ occurrences use any $E$ in this role. This proves (10).

Under the assumed equality, $S\to3/2$ in edge mean square by (7), $\mathbb E_E D\to9/10$, and (8) is tight in every orientation. The averaged inequality (4) is tight too, so both signed parts of (10) vanish in mean: its untruncated sum over the three roles tends to zero by equality and each positive part is negligible. Hence on the edges of a retained triangle
$$
               s_X(E_X)=s_Y(E_Y)=s_Z(E_Z)
                       \quad\text{up to }o(1)\text{ in mean},      \tag{11}
$$
because $t_U(E)=1-S(E)/2+s_U(E)/2$. The estimates here use the original denominator $n^3$.

Use the graph at $t$ of §5. For all but $o(n)$ values of $t$, its two nonnegative errors at the end of §5 are $o(1)$, and
$$
             \mathbb E_{u,v} A(u,v)|a_0(u)-b_0(v)|=o(1)
$$
by (11) and degree concentration. Indeed the graph size is $(1/2+o(1))n$ on typical pivots. On a two-step path $u,z,v$ the two high arcs compare $a_0(u)$ to $b_0(z)$ and $a_0(z)$ to $b_0(v)$. If the shortcut is also high, (11) compares $a_0(u)$ to $b_0(v)$. Each comparison costs $o(1)$ after multiplying by the other bounded factors, so
$$
    \mathbb E T(u,v)A(u,z)A(z,v)|a_0(z)-b_0(z)|=o(1).
$$
Here the part with $T-A$ on the shortcut uses its nonnegative error from §5. Replace $T$ by one using cut at fixed $z$. Consequently $\mathbb E_z a_0(z)b_0(z)|a_0(z)-b_0(z)|=o(1)$. Averaging and rotating gives
$$
               \mathbb E_E s_U s_V |s_U-s_V|=o(1)
                         \quad (U\ne V).                          \tag{12}
$$

By compactness of the unit cube, at all but $o(n^2)$ edges the three scores are within $o(1)$ of one of
$$
                   (1/2,1/2,1/2),\qquad (3/4,3/4,0)
                       \quad\text{and its permutations}.         \tag{13}
$$
Indeed their sum tends to $3/2$ and any two positive limiting scores must be equal. Since $D$ is respectively zero and $9/8$ on the two types, the first type must have limiting edge proportion $1/5$.

This last proportion is impossible. Take a sequence of typical pivots $t$ of §5 with a fraction bounded below of first-type edges, with negligible exceptions to (13), and pass to limiting proportions of all types. Such a choice follows by degree weighting. Let $p>0$ be the limiting fraction of the first type there. Their outgoing high arcs have mass $p/2+o(1)$. They stay within the first type up to negligible mass by (11) since all other incoming scores are within $o(1)$ of zero or $3/4$. The cut bound on $T$ gives $p/2\le p^2$, hence $p\ge1/2$.

If the second type has positive mass at these pivots, a positive fraction of vertices have outgoing score $3/4+o(1)$ or a positive fraction have incoming score $3/4+o(1)$. In the first case let their limiting proportion be $r>0$. By (11) these outgoing high arcs land in the second type, so the cut estimate gives $3r/4\le r(1-p)$, impossible. The incoming case is identical. Therefore $p=1$. But the left side in the local version of (8) then tends to zero instead of one, contradicting tightness at the chosen typical pivots. This proves (9).

## 7. Scope

These bounds concern the moment of loose triangles. They do not establish that the moment tends to zero, that the edge density is bounded strictly below one half, or that four-edge configurations have positive cubic density.


[DATA] [check_angle_separation.py](check_angle_separation.py) passed on 474 systems with 1,108 root thresholds, 23,938 probability tests, 703 nontrivial recombinations with positive marking probability and 17,122 marked crosses. It counted 44,470 finite high-angle incidences in pairs, so the separation is not an exact finite vanishing assertion. The three roles were checked at 58,159 edge positions and the two-step accounting on 10,245 pivot graphs with 3,128,287 ordered triples. The residual from replacing the eligibility matrix by one was nonzero in 5,422 of these graphs and was retained exactly. These checks do not certify the asymptotic deletions, removal lemma or strictness proof.

