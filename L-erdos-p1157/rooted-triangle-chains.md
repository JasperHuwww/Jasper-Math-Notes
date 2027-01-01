# Ordered chains at one actual root, with the other triangles retained

[PROOF, provisional hand proof] The only removal input in §§1–3 is the four-face argument of [five crosses §5](five-crosses.md). The root is a cell of the original table. The vertices of the chain are points of a single part. In §4 an additional repeated-rectangle bound removes the last possible coincidence among the extra points.

## 1. Statement

Use $A,r=(a,b,z),I_r,t_p,s_p$ as in [three root tests §1](three-root-tests.md). A flag $(r,p)$ for $p\in I_r\setminus\{a\}$ names the actual loose triangle
$$
             (a,b,z),\qquad(p,b,t_p),\qquad(p,s_p,z).
$$
Take **any** list $\mathcal L$ of at least $\delta n^3$ flags. For every fixed $h\ge2$ there are $\Omega_{\delta,h}(n^{h+2})$ ordered choices of one root and distinct points $p_1,\ldots,p_h$ with these properties. Write $t_i=t_{p_i},s_i=s_{p_i}$.

* All $(r,p_i)$ belong to $\mathcal L$.
* For every $i<j$ there are cells
$$
       (p_i,s_j,z_{ij}),\qquad(p_j,b_{ij},t_i),\qquad
       (a_{ij},b,z_{ij}),\qquad(d_{ij},b_{ij},z).                 \tag{1}
$$
  Both extra flags $((a_{ij},b,z_{ij}),p_i)$ and $((d_{ij},b_{ij},z),p_j)$ belong to the **same list**.
* All indicated names on each axis are different, allowing only $a_{ij}=d_{ij}$ for the very same pair $i,j$.

If the list uses only flags with the opposite pair $(s_p,t_p)$ absent in a containing table $E$, then also $(s_j,t_i)$ is absent there for every $i<j$. When $N(E)=o(n^3)$, counting unordered witnesses on at most seven points, we can ensure all these absences and also the absences of
$$
      (p_j,s_i),\qquad(p_i,t_j)\qquad(i<j)                       \tag{2}
$$
for the original arbitrary dense list. Thus the same two matchings, at $z$ and at $b$, admit opposite transitive orders with a prescribed third hole on every pair. No demand is made on $(s_i,t_j)$ for $i<j$.

Even omitting the last two cells in (1), this gives $\Omega_{\delta,h}(n^{h+2})$ different unordered configurations of $h^2+h+1$ entries on $h^2+2h+3$ points. With the last two cells included the counts are $2h^2+1$ and $2h^2+h+3$ if there are no exceptions to distinctness. These are counts of the displayed entries alone. Each set has boundedly many descriptions for fixed $h$. The first count applies at every positive density without a supplied list. Indeed there are $\Omega(n^3)$ flags by ordinary triangle removal on the three shadows, subtracting at most $n^2$ coincident triangles. A proof of the removal input for this last fact is in [Latin three links §6](latin-three-links.md).

## 2. Passing from one pair to every fixed length

For each root make a directed graph on its listed points. Draw $p\to x$ for $p\ne x$ when all of (1) and the two extra list tests hold for that ordered pair. For any collections of subsets $S_r$ of the vertex sets with total size at least $\epsilon n^3$,
$$
             \sum_r e(\mathcal G_r[S_r])\ge c(\epsilon)n^4        \tag{3}
$$
for all large $n$. In fact keep only $(r,p)$ with $p\in S_r$ and use the four free variables $(b,t,s,z)$ as in [three root tests §4](three-root-tests.md). The common-output diagonal is $T_b t=N_zs$. Each triple of inputs determines the missing input there. Project the retained list to all four faces. The partite removal argument gives $\Omega_\epsilon(n^4)$ surviving quadruples. The faces $b,t,z$ and $b,s,z$ give the common root and the two listed points $p=T_b t,\ x=N_zs$. The face $b,t,s$ supplies the first and third cells in (1) with their listed flag, the face $t,s,z$ the second and fourth. At most $n^3$ have $p=x$. If every listed flag has its opposite hole, either of these latter faces gives $H_E(s,t)=0$.

For any $\theta,\beta>0$ the consequence of (3) outside at most $\beta n^2$ roots is
$$
              |S|\ge\theta n \quad\Longrightarrow\quad
                  e(\mathcal G_r[S])\ge c'(\theta,\beta)n^2       \tag{4}
$$
for **all** vertex subsets. Otherwise choose a bad subset at each exceptional root and use (3) at $\theta\beta$. The same property holds with the same right side divided by two after any deletions of $o(n^4)$ arrows overall, paying at most another $o(n^2)$ exceptional roots.

Here is the quantitative order of choices for extracting a chain. Start with $\theta_0=\delta/2$, and use root loss $\beta=\delta/(8h)$ separately at each of $h-1$ stages. Given $\theta_i$, choose $c'_i$ from (4) and take $\theta_{i+1}=\min(\theta_i/2,c'_i/4)$. On a common good root in any current set of size at least $\theta_i n$, after the allowed deletions at least $\theta_{i+1}n$ vertices have at least $\theta_{i+1}n$ outgoing neighbours there. This follows by summing degrees, with an arbitrarily small reduction of $\theta_{i+1}$ to avoid rounding. Pick one and restrict to its outgoing neighbours. This gives a positive fraction of all ordered $h$-tuples on each good root with at least $\theta_0 n$ initial points. There were at least $\delta n^2/2$ such roots before the losses. The procedure proves the same chain assertion on **every** subset of size $\theta_0 n$ outside the stated root losses.

If $N(E)=o(n^3)$, discard flags failing the diagonal hole test in (8) of three root tests, costing $o(n^3)$. For (2) delete arrows with a reverse hit in either of the two matchings. Each bad angle in $E$ has at most $n$ choices of the other fixed root coordinate. Thus these extra deletions cost $o(n^4)$. Use the argument with a reduced density floor.

## 3. Distinct names and a common matching

At a fixed root the maps $p\mapsto t_p,s_p$ are injections, and none of their values on listed points is $z,b$, respectively. For a fixed $p_i$ in (1), varying $p_j$ makes $z_{ij}$ vary injectively, and likewise fixing $p_j$ and varying $p_i$. This follows from the row and column rules and the injection to $s_j$. The same two injectivities for $b_{ij}$ use $t_i$. Passing along the matching at $b$ or $z$ gives them also for $a_{ij}$ and $d_{ij}$. For any collision on one part involving different unordered index pairs, freeze all indices except one in their symmetric difference. This leaves at most one possibility. Against a single index keep a free index of the pair different from that one. The argument works against a fixed root name too. Thus all these collisions cost $O_h(n^{h+1})$ in total. The only possible comparison left is between the two new row names on the very same pair, as asserted in §1. Even in that case the four cells in (1) are distinct.

The two matchings are sampled jointly. Selecting two transitive tournaments independently at $b$ and $z$ would not retain the same ordered points, the extra rows or the prescribed flag tests.

## 4. The last collision

Let $\mathcal N_A$ count ordered pairs of ordered rectangles with the same four entries, with the conventions of [prism overlap §1](prism-overlap.md). If $\mathcal N_A=o(n^5)$ we may exclude every remaining collision. In fact at $a_{ij}=d_{ij}=q$ the triangles
$$
 \begin{array}{lll}
       (q,b,z_{ij}), & (p_i,b,t_i), & (p_i,s_j,z_{ij}),\\
       (q,b_{ij},z), & (p_j,b_{ij},t_i), & (p_j,s_j,z)
 \end{array}
$$
are two ordered representations of the very same outer triple $(q,s_j,t_i)$. Their cells recover $b,z,p_i,p_j$ and therefore the root. By prism overlap (2) there are at most $(n^3\mathcal N_A)^{1/2}=o(n^4)$ such arrows. Equation (4) tolerates their deletion.

In particular the further exclusion holds at $N(A)=O(n^2)$ subject to [ordinary scarcity §1](ordinary-scarcity.md) with its cited inverse and local metric inputs. The stronger hypothesis is only needed here for distinctness of the last pair of rows. The auxiliary equality is real on the binary addition table with the full flag list. In that case $z_{ij}=p_i+p_j+z$, $b_{ij}=p_i+p_j+b$, and $q=p_i+p_j+a$ on both sides.
