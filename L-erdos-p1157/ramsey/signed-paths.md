# A metric obstruction to signed anticommutation on a dense array

[PROOF, local research handoff, provisional] This is independent of the BES reductions. No density theorem is required. In particular we do not need an almost everywhere return of the individual permutations, or even permutations.

## 1. Statement

Let $I,T$ have sizes comparable to $n$. Attach to each $t\in T$ a point $v_t$ of a metric space with isometric involution $v\mapsto -v$ and $d(v_t,-v_t)\ge c>0$. Write $\simeq$ for distance tending to zero in probability, also on subevents without renormalization. A sample is diffuse in $r$ coordinates if the atom probabilities of those coordinates are $O(n^{-r})$.

For each $i\in I$ let $P_i$ act on formal signed points by
$$
          P_i(t,e)=(p_i t,e\,s_i(t)),\qquad e,s_i(t)\in\{-1,1\}.
$$
The value of $(t,e)$ is $ev_t$. In a metric comparison of words it is the values that are compared. Start at $(t,+1)$ unless indicated otherwise. Assume

1. Given $i,u$, at most $C$ inputs $t$ satisfy $p_i t=u$, and given $t,u$ at most $C$ indices $i$ satisfy $p_i t=u$, for a fixed $C$.
2. On any samples $(i,t,e,t',e')$ with $(i,t)$ and $(i,t')$ each diffuse, if $ev_t\simeq e'v_{t'}$ then $P_i(t,e)\simeq P_i(t',e')$. This implication may also be used on subevents with the same unconditioned bounds.
3. For uniform independent $i,j,t$,
$$
                     P_i P_j t\simeq -P_j P_i t.
 \tag{1}
$$

**These three hypotheses are incompatible.** The sign in (1) is essential. No estimate on metric balls or on how many vertices can have the same value is used. Condition 2 is a stability condition on signed inputs. For a metric with two disjoint copies labelled by the sign, it is enough to preserve ordinary closeness together with the sign bit. The proof uses only a bounded number of applications of condition 2. Conditions 1–3 also suffice when maps are partial, with $o(n^2)$ undefined positions. Fill missing values successively by choosing an output used fewer than $C'$ times in each of the current row and column, where $C'$ exceeds $C$ and $2\max(|I|,|T|)/|T|+2$. Tests meeting a changed position have negligible mass by diffuseness.

## 2. Comparing two paths

Take a uniform tuple $(t,a,b,c,d)$ such that
$$
                     p_b p_a t=p_d p_c t .
 \tag{2}
$$
This means exact equality of unsigned endpoints. The total number of tuples is $\Omega(n^4)$ by Cauchy–Schwarz at each $t$, and $O(n^4)$ by recovery of $d$ up to bounded multiplicity. For fixed $t$ and any three of the letters there are $O(1)$ choices for the remaining one. If it is the first letter of a path, invert the known second step up to $C$ choices and use the pointwise index bound. Hence $t$ together with any three letters is diffuse. Coincident indices cost $o(1)$.

Write $p=p_a t$, $q=p_c t$. At each of $t,p,q$ any pair of distinct formal letter positions is jointly diffuse with the point, since a first step costs at most one more letter and has bounded fibres. For a sign $\epsilon$ determined by the sample there is the **formal equality**
$$
                      P_bP_a t=\epsilon P_dP_c t .
 \tag{3}
$$
At $p$ we have instead
$$
                      P_bP_a p\simeq -\epsilon P_dP_c p.
 \tag{4}
$$
Indeed apply $P_a$ to (3). On the left swap $a,b$ at $p$ once. On the right swap $a,d$ at $q$, then $a,c$ at $t$, yielding two minus signs. In the last swap comparison we apply $P_d$ to the two near signed points with underlying vertices $p_a p_c t$ and $p_c p_a t$. Both are diffuse jointly with $d$ since $t,a,c,d$ are diffuse and compositions have bounded fibres. This proves (4) after cancelling the same external sign $s_a(t)$ on both sides. No commutation of a map with itself is used.

## 3. Moving either comparison by independent steps

At $t$ or $p$ transport the respective comparison by a fresh uniform letter $i$. The sign of the comparison is preserved. Indeed apply $P_i$ first, using condition 2 if necessary, then move it to the input of both two-letter words, paying two flips on each side. All the tests are diffuse. To spell this out, the point $r=t$ or $p$ together with either pair of word letters $l,m$ has diffuse law. Conditional on $i$, moving from $r$ to $p_i r$ has bounded fibres. The swaps test $i,m,p_l r$ and $i,l,r$. When transferring the second swap by $P_m$ the two points $p_i p_l r,p_l p_i r$ are diffuse jointly with $m$. Applying the fresh letter to an output also has diffuse input with that letter. Hence the same comparison holds at $p_i r$, including after cancelling $s_i(r)$. We can iterate a fixed number of times, since at each step the new start with either pair is still diffuse. No independence of the original comparison sign is required.

## 4. A common endpoint

For independent uniform $i,j,k$, independent also of the sampled paths, consider
$$
                        p_j p_i t=p_k p .
 \tag{5}
$$
Conditionally on the paths there are at most $O(n^2)$ triples $(i,j,k)$ satisfying (5), since $k$ is recovered up to bounded multiplicity. In fact for all but a small fixed fraction of path samples there are $\Omega(n^2)$ such triples, with a fixed constant.

Put $B(v,w)=1_{\{\exists l:p_l v=w\}}$. The law of $(t,p)$ has atom bound $O(n^{-2})$ by the index bound. The required number at an edge $t,p$ is at least
$$
                      \sum_{r,z} B(t,r) B(r,z) B(p,z).
 \tag{6}
$$
Let $B'$ retain just the edges at which this number is below $\eta n^2$. If $B'$ has $m$ edges then
$$
 m\eta n^2\ \ge\
 \sum_{t,p,r,z} B'(t,p)B'(t,r)B(r,z)B(p,z)
       =\sum_{t,z} ((B' B)_{tz})^2
       \ \ge\ \frac{(m|I|/C)^2}{|T|^2}.
$$
The last inequality uses Cauchy–Schwarz and the minimum outdegree $|I|/C$ of the **original** graph. Thus $m=O(\eta n^2)$. Take sufficiently small fixed $\eta$ and use the atom bound. No symmetry of the graph is needed.

Now count triples in (5) with weight $1/|I|^2$ per triple conditional on each sample of (2), without renormalizing. Their total averaged mass is bounded above and bounded away from zero. The mass of any $i,j$ is $O(n^{-2})$ conditionally by recovery of $k$. The mass of any $k$ is $O(n^{-1})$ since given $i,k$ there are only $O(1)$ choices for $j$. Therefore the comparisons transported by $i,j$ from $t$ and by $k$ from $p$ in §3 still hold off negligible mass. At the common point of (5) they give opposite signs of the same comparison. The triangle inequality contradicts $d(v,-v)\ge c$ on the outputs. This finishes the proof.
