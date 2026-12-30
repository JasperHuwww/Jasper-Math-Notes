# Growing covered sets with many choices at each size

[PROOF, provisional hand proof for independent audit] The input is [prism components §1](prism-components.md). The internal triangle requirement was suggested by [swap rims §§7–8](../swap-rims.md), which uses different hypotheses. Here the growth rule changes as well. In particular the count need not stop increasing at sizes comparable to the prism moment.

## 1. Statement

In a partial Latin square $E$ with three parts of size $n$ keep any list of distinct triangles
$$
          (a,j,t),\quad (i,b,t),\quad (i,j,c)
$$
with all three outer pairs $ab,bc,ac$ absent in $E$. Use $m=m(a,b,c)$ for the kept multiplicity and $M=n^{-3}\sum m^2$. Suppose $M\to\infty$. Write $K=\lceil\log M\rceil$ with natural logs. Use the sizes
$$
                             e=6\quad\text{or}\quad 9\le e\le 3n.
$$

* Uniformly at these sizes there are at least
$$
             \boxed{\quad n^3(cM/K)^{\lfloor e/3\rfloor-1}\quad}       \tag{1}
$$
different sets of $e$ cells on **at most** $e+3$ vertices, for an absolute $c>0$ and all sufficiently large $M$. Each is a connected union of kept triangles at one outer label $b$.
* For **exactly** $e+3$ vertices the same count holds with $c=c_\delta>0$ if removing any set of at most $e+3$ vertices having at most $2(e+3)/3$ vertices per part leaves at least $\delta n^2$ cells. Every selected cell lies in a loose triangle inside the selected set. Some disjoint triangles used for padding need not be kept triangles, and connectivity is not claimed in this version. We also give a less restrictive test in §6.
* At half density with subcubic four-cell count and either centre sign vanishing, (1) holds with exact supports and internal triangle coverage through $e\le (3/2-\epsilon)n$ for every fixed $\epsilon>0$. With the occupied sign vanishing, even after deleting $.0893$ of the actual cells one gets $e\le 1.267n$. See §6 for the precise moment and the restrictions.

The internal triangle requirement means a loose triangle of three cells in the selected set, possibly sharing some of its cells with another such triangle. No conclusion at seven or eight follows from this argument.

## 2. A pool of records

Use the notation of [prism components §2](prism-components.md). At fixed $b$ the indices are $I$ (rows $i$ with $(i,b,t_i)\in E$) and $J$ (labels $j\ne b$). An incidence at a root is one kept triangle. Any one index at a fixed root determines it, and at fixed $b$ a pair $(i,j)$ determines the incidence. At either fixed index, $a$ and $c$ separately vary injectively with the incidence. A record is an unordered pair of different incidences at a root. Its four slots are its $I$ pair, its $J$ pair, and its two cross pairs of indices from different incidences. Include $b$ in slots.

Start with all records at roots with original $m\ge M/2$. By [mixed incidence (2)](mixed-incidence.md) there are at least $n^3 M/8$. Alternately peel any nonempty slot with fewer than $M/64$ remaining records or any nonempty root with fewer than $m^2/64$ remaining records, always using the original $m$. The losses are at most $2n^3 M/64$ and $\sum m^2/64$ respectively. At least $5n^3 M/64$ remain. Keep as possible initial seeds all remaining records at labels having at least $n^2 M/32$ records there. This gives at least $3n^3 M/64$ seeds.

Given the seed fix its $b$ throughout. Protect two lists of length $L=\lfloor M/4096\rfloor$.

1. Choose $L$ further incidences at the seed root, avoiding both indices of each type in the seed.
2. Choose $L$ records through the seed's $I$ pair, with all new $a,c$ and all new $J$ indices, including avoidance of the first list. Each forbidden $J$ costs at most two choices, and at this slot different records already have distinct $a$ and distinct $c$. The degree $M/64$ suffices.

Make these choices deterministically. Remove from the pool every record using any of the at most $6L$ new items of types $I,J,A,C$, where $A,C$ denote the two outer coordinates. The seed remains. Each forbidden item costs at most $n^2$ records at fixed $b$, and at most two at a surviving pair slot of the same-type kind, by the index injections. At a root that survives only the index exclusions can apply, each costing at most $m$ records. Thus the remaining pool at $b$ has at least $n^2 M/64$ records, each used same-type slot has at least $M/128$ records, and each used root has at least $m^2/128$. For the last estimate use $6L/m\le12/4096$.

## 3. Growth with a bound on the number of forced steps

Start with the seed. Always take the union of complete records in the pool. Let $k$ count distinct incidences so far, $p$ distinct roots, and $l_\omega$ incidences at each used root. Use $I_0,J_0,A_0,C_0$ for the sets of indices and outer coordinates used. For the number $d$ of cells, the number $v$ of vertices and the available slack $h$, [prism components (2)](prism-components.md) gives
$$
  d=2k+|I_0|,\quad
  h=3+d-v=2+2k-|I_0|-|J_0|-|A_0|-|C_0|.                         \tag{2}
$$
Indeed the $k$ arms of each type are distinct and the only repeated middle cells are those of a common $I$ index. The holes separate the two outer coordinate sets from their corresponding middle endpoints. Every record adds at most six cells.

Until the stopping rule in §4, use the first applicable step below. The choices of an eligible root or slot are deterministic given the history. Whenever selecting a record from a specified class choose uniformly among eligible records.

1. **Fill a root.** If some used root has $l_\omega<K+2048m/M$, choose a record there comprising two new incidences. There are at least $m^2/256$ choices, since the used incidences rule out at most $l_\omega m=o(m^2)$ uniformly for $m\ge M/2$. This step cannot decrease $h$.
2. **Start a new root.** If $h\ge2$ choose a record at any unused root of the pool. Since all used roots have been filled to their thresholds,
$$
                \sum_{\rm used}m^2
                 \le n\sum_{\rm used} m
                 \le n M k/2048 \le 3n^2M/2048,
$$
as long as $d\le3n$. Thus at least $n^2 M/128$ choices remain. By (2) this can cost at most two units of slack.
3. **Use a singleton.** Otherwise $h<2$ and $k\ge Kp$. By (2)
$$
          (k-|I_0|)+(k-|J_0|)< |A_0|+|C_0|\le 2p .             \tag{3}
$$
For $K>4$ an $I$ index must occur in only one incidence. Take a previously added record containing that incidence, and use its $I$ pair as a slot. Exclude the record using the singleton incidence. It is unique there. At least $M/256$ choices remain. There is at least one new incidence. With two new incidences at most two new outer coordinates and two new labels are added. With one new incidence the root is old and at most one label is added. In both cases $h$ cannot decrease.

The third step never uses the same singleton twice. In fact $k-|I_0|$ never decreases and increases by at least one at every third-type step. Just before the last such step it is less than $2p$ by (3). Thus there are at most $2p$ such steps in the whole history, with final $p$ understood. Also $p\le k/K+1$, since each new root after the first can be introduced only when all previous ones reach their thresholds. This includes a root introduced by the third step.

## 4. Stopping and exact padding

For $e\ge K$ and $K\ge12$ use the following stopping rule. In the exact case put
$$
  h=3t+s,\quad 0\le s\le2,\qquad
  W=d+3t+2s=d+h+s .
$$
For the at-most case take $W=d$ and $s=t=0$, leaving any slack unspent. Initially $W=6$. Stop as soon as $W\ge e-19$. Each step increases $W$ by at most fourteen, since $d$ increases by at most six and $h$ increases by at most the increase in $d$. It need not increase at every step. The procedure stops since $W\ge d$ and $d$ increases strictly. At stopping
$$
                              6\le e-W\le19 .
$$
This holds also for stopping on the seed. Fix any expression $e-W=3x+4y$ with $x,y\ge0$, possible for all these integers. In particular $x\le6,y\le4$.

* Choose $x$ distinct protected incidences from the first list. From the second choose $y$ distinct protected records. The additions cost $3x+4y$ both in cells and in vertices.
* From $s$ further distinct records of the second list take just the incidence on a fixed one of the two seed middle cells. This adds two arms and three vertices per choice, spending $s$ units of slack. The new $a,c,j$ were protected together.
* In the exact case add $t$ loose triangles one at a time, disjoint in vertices from everything used so far. These spend the other $3t$ units of slack.

Use uniform choices at each step among the available items. Protection is needed only until the first two bullets finish. It works regardless of all collisions during growth. Every disjoint triangle has six vertices with two per part. To see the remaining density hypothesis applies, at the end of the second bullet all cells come from incidences at $b$. With $k'$ such incidences and $p'$ roots, the label part has at most $1+k'$ vertices, and the two other parts have at most $k'+p'$ each. Here $p'$ for the nonpadding growth was at most $k/K+1$, and at most $y+s\le6$ more roots occur. In particular for large $K$, since $e\ge K$, the maximum part size before or during disjoint padding is at most
$$
           (e-3t)(1+1/K)/2+7+2t \le 2(e+3)/3 .                  \tag{4}
$$
For the final inequality use $e-3t=d+3x+4y+2s$, $h\le d+3$, and hence $e-3t\ge(e-3)/2$. The total vertex count is at most $e+3$ throughout. A remaining table with $\delta n^2$ cells has at least $c'_\delta n^3$ loose triangles for large $n$. In the graph on its three shadows the actual cells give at least $\delta n^2$ edge-disjoint triangles, so [triangle removal](https://arxiv.org/abs/1006.1300) gives $\Omega_\delta(n^3)$ graph triangles. Subtract the actual cells. Each remaining graph triangle decodes a loose triangle. Thus the last step can be carried out. In the at-most case the entire union is on kept triangles sharing $b$.

## 5. Counting outputs without a factorial loss

Fix an output set $U$ of size $e$. Bound its probability in the process with a uniform initial seed. At each node take the fraction of choices adding only cells in $U$. The probability of ending with $U$ is at most the maximum, over compatible paths, of the product of these fractions. Indeed the conditional success probability is bounded by the compatible fraction times the largest conditional success probability among compatible children. A node with no compatible child has zero success probability. This argument allows different stopping times.

The seed fraction is $O(e^2/(n^3 M))$ by the opposite-arm decoding of [prism components §4](prism-components.md). At its fixed $b$ let $f_\omega$ be the number of kept incidences at $\omega$ supported by $U$. We have $\sum_{\omega:\,b\ {\rm fixed}}f_\omega\le e$, since at fixed $b$ an arm $(a,j,t)$ determines its incidence and must be in $U$. Write $f_i$ for the corresponding totals at $I$ indices, also summing to at most $e$.

* At a fill choice the fraction is at most $256(f_\omega/m)^2$. At the $j$-th fill of the same root, $j\le l_\omega<K+2048m/M\le2050K m/M$. Thus the fraction is at most $(C K/M)^2(f_\omega/j)^2$ for an absolute $C$. Over all fill steps the extra factors have product at most $\exp(2e)$, since $f^q/q!\le\exp(f)$.
* At a new-root choice of step 2 the fraction is at most $128e^2/(n^2 M)\le1152/M$. At a singleton step it is at most $256 f_i/M$, since at the slot an incidence at $i$ determines the entire record. The singleton indices are distinct, so the product of the $f_i$ factors is at most $\exp(e)$.
* The $x+y+s$ protected choices each have fraction $O(e/M)$, again by the incidence injection including for the partial records. Their number is bounded by twelve. A disjoint triangle choice has fraction $O_\delta(e^2/n^3)=O_\delta(1/M)$, since two cells can be extended to a loose triangle in at most two ways and $M\le n$.

Write $u$ for the number of fills, $w$ for the combined number of steps 2 and 3. Thus $w\le3p\le3e/K+3$. Put
$$
 H=1+2u+w+x+y+s+t.
$$
Since $e\le6+6u+6w+3x+4y+2s+3t$, we have $e/3-H\le1+w+y/3$. Consequently, for $e\ge K$,
$$
 \Pr(U)\le n^{-3}\exp(O_\delta(e))(K/M)^H
            \le n^{-3}\exp(O_\delta(e))(K/M)^{\lfloor e/3\rfloor-1}.
$$
Indeed $(3e/K+6)\log(M/K)=O(e)$. The constants are absolute in the at-most version. Taking reciprocals and decreasing $c$ proves (1).

For $e<K$, start with a seed and write $e-6$ as a sum of threes and at most one four or five. This is possible for all the stated sizes. Take a record on its $I$ pair for four or on a mixed slot for five, then single triangles at its root for the threes, always avoiding previously used new items. Each nonseed choice has $\Omega(M)$ options by [mixed incidence §3](mixed-incidence.md). They give equality of both new counts. There are $\lfloor e/3\rfloor-1$ choices including the seed. At the mixed slot the incidence at its fixed $I$ already determines the record. Thus each subsequent fraction is $O(e/M)$, and the seed fraction is as before. Using $e\le K$ and absorbing the extra polynomial in $e$ proves (1) here too.


## 6. The half regime and deletion

In a table of density $1/2+o(1)$ with $N=o(n^3)$ the three shadows have cut discrepancy $o(n^2)$ from the constant $1/2$, and the degree error from $n/2$ sums in absolute value to $o(n^2)$ by [half cap §7](../half-cap.md). Suppose the table used for the construction is a subtable obtained by deleting at most $(1-\rho+o(1))n^2/2$ actual cells, for a fixed $0<\rho\le1$. Use $M$ computed on any kept list **in the subtable**. Let the proportions of the vertices used up to a padding step be $x\ge y\ge z$ after permuting the parts, and let $q=x+y+z\le (e+3)/n$. To upper bound the number of ambient cells touching these vertices, count the three degree sums and subtract the two pair intersections with the largest part. This never undercounts a cell, including one meeting all three used sets. By the cuts at least
$$
          \frac{n^2}2\big(\rho-q+x(q-x)-o(1)\big)               \tag{5}
$$
actual cells survive in the subtable. When $q\le Q=(e+3)/n$ and $x\le2Q/3$, one has
$$
        q-x(q-x)\le Q-2Q^2/9\qquad(0\le Q\le3/2).
$$
Indeed when $x\in[Q/3,2Q/3]$ use $x\le1$ and increase $q$ to $Q$, then minimize the quadratic product at either endpoint. For $x<Q/3$ use $q\le3x$ to get at most $3x-2x^2$, increasing up to $Q/3$. Thus the hypothesis of §1 for exact sizes holds whenever
$$
                 e/n\le (9-\sqrt{81-72\rho})/4-\epsilon           \tag{6}
$$
with fixed $\epsilon>0$. More generally (5) need only be positive with fixed margin at the stages when a disjoint triangle is actually required. The construction uses no fresh cells at any other time.

* If either $K_\sigma^Y=o(1)$, [root incidence §4](../root-incidence.md) gives $M\to\infty$ inside the restriction to any set of labels of density at least $\rho>0$. That restriction deletes at most $(1-\rho+o(1))n^2/2$ cells by the same degree estimates. In particular with all labels use $\rho=1$. The at-most version through $3n$ uses no disjoint padding.
* If $K_+^Y=o(1)$ then the list of surviving triangles from [matching quarter §§1,7](matching-quarter.md) has $M/v_*^{1/(5\cdot10^{11})}\to\infty$ even after arbitrary deletion of $.0893|E|$ original cells, as in [prism components §5](prism-components.md). Here $v_*=n/(1+N/n^2)$. With $\rho=.9107$ we have $\rho-1.267+2(1.267)^2/9>0$. Thus the exact conclusion holds through $1.267n$. If $M/K$ in (1) is replaced by $v_*^{1/(5\cdot10^{11})}/\log v_*$ the estimate still holds eventually, by monotonicity of $x/\log x$ for $x>\exp(1)$. By successive deletion one can pack any sequence of the indicated sizes of total at most $.0893|E|$ edge-disjointly. All hypotheses about the centre, $N$ and the cut bounds concern the original table.

In both assertions seven and eight remain omitted. The additional hypotheses for [prism completion](prism-containers.md) suffice for internal triangle coverage at those sizes too. At seven an extra edge completing $ij'$ makes a loose triangle with the two old edges at $c$. The eighth cell either completes another cross or forms a triangle with the seventh and the first middle cell. For such an application the hypotheses and the availability of the two extra cells must be checked in the actual table where the count is required.


## 7. Combining the ranges and finite checks

For arbitrary fixed $\rho>0$ the occupied hypothesis also yields a qualitative moment in **every** subtable of at least $\rho n^2/2$ cells by [centre split (12)](../centre-split.md). Use the list of all triangles in it on original holes. This gives (1) with $M\gg_\rho 1/D_4(g)$, without a power rate, and (6) on exact sizes. In particular for each fixed number of colours one dense class works through this range.

In (6) with all labels one can extend the exact conclusion to $(3-\epsilon)n$ by using [star growth (2)](star-growth.md) at the larger linear sizes. Indeed its count is greater than (1) there since $M\le n$. Similarly after arbitrary deletion of $.0893|E|$ under the occupied hypothesis the exact range extends to $2.244n$, by star growth §5. For this last extension coverage is by surviving triangles on original holes. A prescribed score threshold is not imposed on the covering triangles. These extensions concern the count of **covered sets**, with no requirement of a specified initial prism for the larger sizes. No centre assumption is needed in star growth itself.

[DATA] [Checker](check_covered_prisms.py) on partial Latin boards with 64 central indices used small finite thresholds rather than the asymptotic ones. There were 160 unions with 6,484 fill choices, 1,308 unrestricted new-root choices, 190 singleton choices and 80 exact outputs. In 25 and 28 runs the partial-record corrections used respectively one and two additional triangles. The local decoding, incidence and slack identities and 6,306 step-size comparisons passed. These checks do not prove the uniform branch probabilities or the asymptotic inputs.

