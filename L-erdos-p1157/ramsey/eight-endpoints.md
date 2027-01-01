# Endpoint costs in the eight-entry packing

[Provisional hand argument using [eight count](../eight-count.md) and [eight packing](../eight-packing.md) through §12.942.] These are comparisons on the ordinary partial Latin table. No converse to the octahedron estimate is used.

## 1. The endpoint Gram matrix

Keep the starting point $s$ of the second simultaneous step sequence in the definition of $H$ in eight count §2. Thus $H_s(a,b,u)$ counts ordered column pairs $p,q$ taking $(a,s)$ to $(b,u)$ by $(P_q^{-1}P_p,Q_q^{-1}Q_p)$. Write $J_{st}$ for the number of ordered cycle/path diagrams before imposing any distinctness, including the endpoint requirement that the path goes from $s$ to $t$. Then
$$
      J_{st}=\sum_{a,b,u}H_s(a,b,u)H_t(a,b,u),\qquad
      \operatorname{tr}J=\sum_w L_E(w)L_F(w)
                          \le n^5\sqrt{\nu_E\nu_F}.               \tag{1}
$$
The second half is taken backwards. The three equalities in the key $(a,b,u)$ are exactly the closure and the two middle joins. This proves the Gram formula. The trace counts fixed starts of both words with repetitions allowed. In particular for one table the trace is $\nu n^5$ with the corresponding orientation. The injective count matrix need not be positive semidefinite. We use entrywise domination by the original matrix.

For any directed forbidden graph of maximum in- and out-degree $r$ the cost is at most $r\operatorname{tr}J$, since $2J_{st}\le J_{ss}+J_{tt}$. Alternatively a list of $b$ ordered pairs with no load control costs at most
$$
             n^5\sqrt{\nu_E b/n}.
$$
Indeed $F_b(w)$, the number of accepted path starts, is at most $n$, with sum at most $bn^3$ since a path with given endpoints uses three interior vertices. Apply Cauchy to $\sum L_E F_b$. Neither bound needs a regularity assumption.

## 2. Prune once before the adaptive rounds

For a single table let $\nu$ be the maximum normalized ordinary count over the requested orientations. In the equal-table case permuting the three axes of the octahedron gives the same count. Use the maximum to avoid needing this identification. Fix the density and loss parameters $\delta,\epsilon$ of eight packing §1.

Before its pruning step, in the original host and for each endpoint axis, remove vertices with
$$
        J_{ss}>K\nu n^4 \quad\text{or}\quad
        D_s>K(\nu+14/n)n^4 ,
$$
where $D_s$ counts all diagrams starting at $s$ with a forbidden coincidence, including returns. By (1) and eight count §3 this removes at most $2n/K$ vertices per axis, hence at most $6n^2/K$ entries altogether. Take $K$ so this fits half the loss budget. Then apply the same degree and rectangle pruning to the remaining host with the remaining budget. This is the order of the deletions. The diagonal and coincidence controls remain true under all later deletions, and the degree and rectangle estimates are secured after this preliminary step.

Let $S$ be the unpaired endpoint set in a round. The conditional two-step estimate gives at least $c^2 |S|^2 n^3$ raw diagrams with the internal exclusions. Compare to the original host for every loss. The coincidences cost at most $K(\nu+14/n)n^4 |S|$. Each ordered forbidden pair costs at most $K\nu n^4$ by (1). Thus a maximal matching subject to the same entry and internal-load restrictions leaves
$$
        O_{\delta,\epsilon}\left(1+\nu n+\sqrt{b\nu n}\right)       \tag{2}
$$
unpaired, for a list of $b$ forbidden pairs. In fact if the forbidden degree is at most $r$, use $b\le r|S|$ at the final set, giving
$$
                  O_{\delta,\epsilon}(1+(r+1)\nu n).               \tag{3}
$$
Both orientations are included for an unordered forbidden pair. At the empty set there is no division to perform.

For $\nu=o(1)$ a list with $b\nu=o(n)$ therefore costs only $o(n)$ unmatched vertices. In particular the first $r_n$ rounds per axis may forbid all previous pairs with $o(n)$ left unmatched whenever $r_n\nu=o(1)$ and the linear round budget allows these rounds. For any fixed unmatched fraction $\zeta>0$, one can take $\lfloor c_{\delta,\epsilon,\zeta}\min(n,1/\nu)\rfloor$ pair-disjoint rounds. In all rounds retain the simultaneous entry disjointness and internal per-round loads of eight packing §4. The estimates use the same original Gram and coincidence bounds even for adversarial choices of the sets and earlier rounds. No estimate here forces a prescribed individual pair or makes the eight-entry configuration into a four-entry witness.

## 3. Physical balls and names from the same Gram matrix

Work on one partial Latin table of density $\delta$. Suppose each of its entries satisfies $d(A_x B_p,C_z)\le e$ in a group with bi-invariant distance. One can first remove an arbitrary error list, using the remaining density and the original upper bound on the ordinary count. For each row $s$ put
$$
       h_s=\sum_{a,b,u}H_s(a,b,u),\qquad
       b_s=|\{t:d(A_s,A_t)\le8e\}|.
$$
Then
$$
         \left(\sum_s h_s/\sqrt{b_s}\right)^2\le n^3\mathcal N .   \tag{4}
$$
Indeed at one key $(a,b,u)$ the contributing $A_s$ are all within $4e$ of $A_u A_b^{-1} A_a$, by the two transports $A_a B_p B_q^{-1}\simeq A_b$ and $A_s B_p B_q^{-1}\simeq A_u$. Hence the number of contributing starts is at most $b_s$ for each such $s$. Thus the sum of $1/b_s$ over the support of a key is at most one. Apply Cauchy over the incident pairs of keys and starts, using $\sum H_s^2=\mathcal N$. No injectivity of the diagram is needed.

In particular, on the dense core in §2 one has $h_s\ge c n^3$ for all starts on a given axis. If distinct names are at distance greater than $8e$, let $p_i$ be the physical name proportions on this core of $m$ rows. Then
$$
                  \left(\sum_i\sqrt{p_i}\right)^2
                  \le \frac{\nu n^2}{c^2m}.                       \tag{5}
$$
This bounds the effective number of names, allowing nonuniform frequencies. The pruned diagonal also gives an actual count bound. Pick one start per distinct name. The corresponding supports of $H_s$ are disjoint, and each occupies at least $h_s^2/J_{ss}\ge c^2n^2/(K\nu)$ keys on the pruned core. Thus the number of distinct names there is at most $K\nu n/c^2$. The same applies to the packing number at separation strictly larger than $8e$, without any separation assumption on the full image.

### Keeping the repeated rows

Suppose $b_s\le b$ uniformly. The number of choices of $(s,a,b',u)$ with nonzero $H_s(a,b',u)$ is at most $bn^3$. Also
$$
                 \sum_s h_s\ge\delta^4 n^4
$$
by two Cauchy inequalities on the column-label shadow, or eight count §2. Thus $\nu\ge\delta^8/b$. In particular an exact full group table with $b=1$ attains this bound at density one.

Here is a refinement useful when $b\to\infty$ and at fixed density. With $(a,s)$ the starting pair and $(b',u)$ the middle pair, separate out two subfamilies.

* If $a=s$, then $b'=u$. The number of records at that position equals the common label degree of rows $a,b'$ in their row-label shadow, each label fixing the two columns. The sum of squares is at least $\delta^4 n^4$ by Cauchy twice.
* If $a\ne s$, $b'=a$ and $u=s$, the two columns must coincide. The number of records equals the common column degree of rows $a,s$. The sum of squares is at least $\delta^4 n^4-n^3$, dropping the equal rows.

The removed records have total mass at most $2n^3$. The rest still have support at most $bn^3$ and integral multiplicities, so
$$
    n\nu\ge 2\delta^4-1/n+
    \max\left(x,\frac nb x^2\right),\qquad
               x=(\delta^4-2/n)_+ .                              \tag{6}
$$
For the exact or recovered group of [saturated names](../saturated-names.md) or [exact names](../exact-names.md), restrict to the retained classes and correct entries before applying (6). Their density is $1/2+o(1)$ and $b=(1+o(1))n/m_*$ uniformly as an upper bound on fibre sizes. Consequently
$$
        n\nu\ \ge\ 1/8-o(1)+
            \max\{1/16-o(1),(1/256-o(1))m_*\}.                    \tag{7}
$$
The last error is relative to $m_*$. This refines the order of the possible name count in terms of actual ordinary octahedra. It does not force any nontrivial names.

[The finite comparison](check_eight_endpoints.py) checks (1) on 84 original or mixed pairs of tables up to order eight, comparing full words with paired half-words before removing coincidences. The uniform loss estimates use the proofs above.

## 4. Integer interpolation, including the two diagonals

Here is a finite strengthening which also works close to the full-table case. For integers $t\ge0,k\ge1$ put
$$
   Q(t,k)=k l^2+(2l+1)(t-kl),\qquad l=\lfloor t/k\rfloor .
$$
It is the least square sum of $k$ nonnegative integers of total $t$, by moving a unit from the largest to the smallest whenever the two differ by at least two. Both $Q(t,k)$ and $Q(t,k)-t$ are nondecreasing in $t$. For $n\ge2$ and $E$ actual entries in the table after any deletion, put
$$
        q=n(n-1),\qquad T=Q(E,n)-E,\qquad U=Q(T,q).
$$
Under the uniform upper bound $b$ of §3, taken integral,
$$
      \mathcal N\ \ge\ Q(E,n)+2U+
                  Q\big(U-T,\, b n(n-1)^2\big).                    \tag{8}
$$

To see this, pad the parts with isolated points to size $n$. In either of the two row shadows the ordered off-diagonal row codegrees sum to at least $T$, by counting ordered unequal pairs of rows at each common neighbour. Their square sum is at least $U$. In the first family of §3 add the equal-row square sum at least $Q(E,n)$. In the second family use only the off-diagonal count.

In the remaining family the two intermediate labels are distinct and the two columns are distinct. Conversely these two conditions give precisely this family. Write $c_{zz'}$ for the common column degree of distinct labels $z,z'$. The remaining mass is
$$
       \sum_{z\ne z'}c_{zz'}(c_{zz'}-1)\ge U-T,
$$
by the same argument applied to the column-label shadow, using monotonicity of $Q(t,q)-t$. A key $(a,b',u)$ now has $a\ne b'$ since $p\ne q$ (here $q$ denotes the second column), and $b'\ne u$ since the labels are distinct. This leaves at most $n(n-1)^2$ possible keys, each with at most $b$ starts. Integer minimization proves (8). No zero padding changes the counts or the support of a used key. At density one and $b=1$ all inequalities are equalities for a group table.

Write $\phi(y)=y^2+\{y\}(1-\{y\})$, with braces denoting fractional part. In the half-density application, using the same trimmed table and $m_*$ as in (7), this gives
$$
        n\nu\ge 1/8+\frac{\phi(m_*/16)}{m_*}-o(1+m_*).            \tag{9}
$$
Indeed $U/n^4=1/16+o(1)$ and $T=O(n^3)$. The support cap divided by $n^4$ is $(1+o(1))/m_*$ on taking $b$ to be the maximum retained fibre size. Use $Q(t,k)=k\phi(t/k)$ and the piecewise slopes $2l+1$. The interpolation matters for bounded $m_*>16$ not divisible by sixteen. For a growing number of names the error is relative.


## 5. All rich pairs simultaneously

This is a finite rounding rule for the actual diagrams, with no group assumptions. Take one cyclic order of the other parts for each endpoint axis. Write $I_{st}$ for the number of ordered **injective** diagrams with prescribed endpoints $s,t$ in one of these orientations, including the axis in the index. One can simultaneously prescribe
$$
           r_{st}=\left\lfloor I_{st}/(2048n^3)\right\rfloor       \tag{10}
$$
copies at **every** ordered pair. All entries across all the requested copies can be taken distinct. There is no cap on vertex use other than the one implied by distinct entries. This result can be vacuous if all the individual counts are small.

Choose independently for each requested copy a uniform diagram of its type. For any one entry the sum of its inclusion probabilities is at most $24/2048$, by the $8n^3$ load bound per axis from [eight count §3](../eight-count.md), since a diagram receives weight at most $1/(2048n^3)$ over the copies of its type. Thus the sum of the probabilities of pair collisions involving one copy is at most $8\cdot24/2048$, by first fixing its diagram. For a bad event $E$ that two copies collide, use the other events involving either copy as its dependency neighbourhood. The sum of the neighbours' probabilities is at most $2\cdot8\cdot24/2048<1/4$. The weights $x_E=2\Pr(E)$ are less than one and satisfy
$$
       x_E\prod_{F\sim E}(1-x_F)\ge\Pr(E).
$$
For completeness, discard zero-probability events. Induct on the size of a conditioning set of avoided events to bound the conditional probability of $E$ by $x_E$. First condition on avoiding the non-neighbours, whose avoidance is independent of $E$. In adding avoidance of the neighbours, the numerator only decreases and the denominator is at least the product of their $1-x_F$ by the induction hypothesis, adding one neighbour at a time. This also proves positivity of the conditioning events by the chain rule. Hence avoiding all collisions has positive probability.

In particular suppose all entries obey the group equations exactly with fibre size at most $b=o(n)$ on each axis. Only same-name pairs can have $I_{st}>0$, by transport. Thus the total rounding loss across the three axes is at most $3nb=o(n^2)$. At density bounded below and $\nu=o(1)$ this gives $\Omega(n^2)$ disjoint diagrams even while preserving the indicated quotas on **every** pair. Apply to a correct subtable if necessary. The small-fibre hypothesis is only needed here for the rounding loss.

## 6. Near the support lower bound

Consider a sequence of correct subtables with fixed limiting density $\delta>0$ named in groups of order $m\to\infty$, $m=o(n)$. Suppose every class on every axis has size at most $(1+o(1))n/m$, and each axis has $(1-o(1))n$ vertices. Assume
$$
                \mathcal N\le(\delta^8+o(1))mn^4 .                \tag{11}
$$
This upper bound may be taken on the original table. It is an additional hypothesis. The stated class assumptions imply total variation $o(1)$ from uniform, even with missing names.

Fix an axis and put $D_s(a,b,u)={\bf1}_{A_s=A_u A_b^{-1} A_a}$. The same notation applies after cyclically permuting the equation $A B C^{-1}=1$. We have $\sum D_s\le(1+o(1))n^4/m$, $\sum H_s\ge(\delta^4-o(1))n^4$, $H_sD_s=H_s$, and $\sum H_s^2=\mathcal N$ in this subtable. Put $\lambda=\delta^4 m$. Expansion gives
$$
         \sum_{s,a,b,u}(H_s-\lambda D_s)^2=o(m n^4).               \tag{12}
$$
In the product $HH^{\mathsf T}$ replace both factors by $\lambda D$. The total absolute error over all ordered endpoints is $o(n^5)$. Indeed at each key all three vectors $H,\lambda D,H-\lambda D$ are supported on at most $(1+o(1))n/m$ common possible starts. Bound the entrywise absolute sum of a rank-one product by this size times the two Euclidean norms and sum by Cauchy, using (12). The ideal product vanishes for distinct names. At every same-name pair it equals
$$
         \lambda^2 \sum_{a,b,u} D_s(a,b,u)
                       =(\delta^8+o(1))m n^3 .
$$
For the last equality, choose $a,b$ independently and observe that the required value of $A_u$ is within $o(1)$ of uniform in total variation, uniformly in the fixed $A_s$, by translating the law of $A_a$ or its inverse. The maximum atom bound for $u$ then gives relative error $o(1)$ in the match probability $1/m$.

Removing noninjective diagrams costs at most $\mathcal N+14n^4=o(n^5)$ in all by eight count. Hence on each axis
$$
        I_{st}=(\delta^8+o(1))mn^3
        \quad\text{for all but }o(n^2/m)\text{ same-name pairs}.    \tag{13}
$$
Use a slowly vanishing relative tolerance in Markov's inequality. By (10), **simultaneously** at all these good pairs there are $\Omega_\delta(m)$ entry-disjoint diagrams per pair, even across the axes. Hence after arbitrary deletion of $o(n^2)$ entries only $o(n^2/m)$ further pairs can lose even half their allocated diagrams. The diagram selection precedes the deletion. The exceptional pairs need not be evenly distributed over the vertices.

For any other metric chart with equation error at most $e$ except on $o(n^2)$ entries, almost every same-name pair in this sense has distance at most $8e$ in that chart. In each fibre choose a representative minimizing the number of points at distance greater than $8e$. The total number of exceptions is $o(n)$ by first ignoring fibres of size below $n/(2m)$, whose total physical mass is $o(n)$, then averaging within each remaining fibre. This conclusion needs no separation of the other chart. It does require (11). The half-density result below uses different hypotheses.

