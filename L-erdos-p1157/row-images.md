# Removing both input multiplicities in a partial group chart

[PROOF, provisional hand proof for priority review] This removes the additional coverage tests in [domino groups §1](domino-groups.md). It starts at the same representation as [pointed rows §1](pointed-rows.md) and [doubled rows §1](ramsey/doubled-rows.md). The new step uses the projected support of **each physical row**, including a row whose label has no second copy. No progression lower bound is needed. The group count in the final step depends on [group gap](group-gap.md).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table with parts of size $n$. Suppose it has density at least $1/2-o(1)$ and $o(n^3)$ four-sets on at most seven points. Discard $o(n)$ vertices per part and $o(n^2)$ further cells if needed. Suppose the remaining table has maps into a finite group $L$ of order $m=(1+o(1))n$ satisfying
$$
                          \alpha_x\beta_y=\gamma_z                 \tag{1}
$$
on its cells with $\gamma$ injective. The input maps may be arbitrary. Then, on the remaining table, **each** input map becomes injective on discarding $o(n)$ more vertices. Thus this situation is impossible by [group gap §1](group-gap.md).

Indeed [half cap §§1,7](half-cap.md) implies density $1/2+o(1)$ and vanishing cut errors from half on the three shadows. This persists through all of the stated losses. Discard atypical vertices from all parts so every surviving vertex has degree $n/2+o(n)$ uniformly. The number discarded is $o(n)$ on each part by the degree cuts, and the change at each surviving vertex is $o(n)$ by linearity. On all except $o(n^3)$ ordered pairs of cells at a common coordinate, exactly one of the opposite pairs is covered. This follows by the same cut calculation as [matrix flips (1)](matrix-flips.md), in the retained table.

The fibres of $\alpha$ have disjoint physical column supports within each fibre. Two cells in the same column at rows of a common image would have the same symbol by (1) and injectivity of $\gamma$. Thus each fibre has size at most two, and when its size is two its rows together cover all but $o(n)$ physical columns. The analogous conclusions hold for $\beta$. Write $A$ for the set of row labels of multiplicity two, $M$ for the absent row labels. Hence $|M|=|A|+o(m)$. We will prove
$$
                \Pr_{a,r\in L}\{a,r\in A,\ a r^{-1}a\notin M\}
                                    =o(1).                         \tag{2}
$$
By [reflection cube (2)](reflection-cube.md) this implies $|A|=o(m)$. For columns transpose and invert all three maps to reverse the multiplication order. After the further losses the table embeds in a full group table of order $(1+o(1))n$, still with density $1/2+o(1)$. This gives the contradiction claimed above.

## 2. Most physical rows have few near periods

For any retained row $x$ put
$$
           S_x=\{\beta_y : (x,y)\text{ is covered}\}\subset L.
$$
The column labels at this row are distinct, since equal labels would repeat the symbol. Write $d_x(h)=|hS_x\triangle S_x|/m$. We claim
$$
      \lim_{\epsilon\downarrow0}\limsup_n
        \frac{1}{nm}\#\{(x,h):d_x(h)\le\epsilon\}=0.                \tag{3}
$$
No uniqueness among columns with a common label on different rows is assumed.

First, the cut of the row-column shadow $F$ implies that almost every row pair has $(1/4+o(1))n$ common **physical** columns. This follows by the first two moments of the common-neighbour count using the two-star and four-cycle counts, with discarded vertices padded by zero. Suppose (3) fails. On a subsequence choose $\epsilon_n\downarrow0$ and at least $\lambda n$ rows each having at least $\lambda m$ such shifts, for some fixed $\lambda>0$. Take one representative from these rows at each distinct image, retaining at least $\lambda n/2$ of them.

For each chosen row the shifts generate a subgroup $H_x$ of index at most $1/\lambda$, on which $d_x$ is uniformly $o(1)$. Indeed $d_x$ is subadditive and symmetric, and the word diameter in this symmetric set is at most $\lceil3/\lambda\rceil$ by disjoint translates about every third vertex of a geodesic. Apply the pointed coincidence lemma [pointed rows (2)](pointed-rows.md) to the chosen row images, using the permutation action on the left cosets of each $H_x$ in a common bounded symmetric group. There are $\Omega(n^2)$ ordered row pairs $x,x'$ with
$$
                       h=\alpha_x^{-1}\alpha_{x'}\in H_x\cap H_{x'}.
$$
For each typical such pair and almost every common physical column $y$ of label $b$ we have $hb\in S_x$ and $h^{-1}b\in S_{x'}$. The failures cost $o(n)$ columns since $b$ occurs at most once on each row. Thus **both** opposite row-symbol pairs are covered at the column angle. The corresponding products are $\alpha_x h b=\alpha_{x'} b$ and $\alpha_{x'}h^{-1} b=\alpha_x b$. Equal products identify the actual symbols by injectivity. This gives $\Omega(n^3)$ bad column angles, a contradiction. It proves (3).

## 3. Reflecting through a doubled row

Use a retained physical row $x$ with label $d$ and a step $h$. Set
$$
                       a=dh,\qquad r=dh^2.
$$
We show that the conditions $a,r\in A$ force $h$ to be a near period of $S_x$ in the following averaged sense:
$$
                \frac1{nm}\sum_{x,h}1_A(dh)1_A(dh^2)d_x(h)=o(1).
                                                                    \tag{4}
$$
Choose any column $y$ incident to $x$, of label $b$. We identify actual symbols by their group labels. Except at negligible cost there is a row $p$ of label $a$ incident to $y$. Its cell has symbol $ab$. Use the following implication.

* If the opposite pair $(p,db)$ at this column is covered, the covering column $y'$ has label $a^{-1}db=h^{-1}b$. At row $p$ the angle with columns $y,y'$ already has $(y,db)$ covered by $x$. Its other opposite pair $(y',ab)$ is covered too, since the doubled label $r$ supplies a row at $y'$ and $r h^{-1} b=ab$. Thus this case costs a bad row angle or a failure of the indicated coverage.
* Otherwise the column flip at $y$ forces the pair $(x,ab)$ to be covered. Its covering column has label $d^{-1}ab=hb$. Hence $hb\in S_x$.

Here is the error accounting on the full $(x,h,y)$ denominator. Ignore the identity step at cost $O(n^2)$. There are $o(n^2)$ pairs of a doubled label and a physical column at which neither row is available. For the test at $(a,y)$ choose $h$ and then $x$ has at most two choices. For the test at $(r,y')$ choose $h$, then $d=r h^{-2}$ and $b=h\beta_{y'}$, giving at most four choices of $x,y$. The bad column angle determines $x,y,p$, hence $h=d^{-1}a$. The bad row angle determines $p,y,y'$, hence $h=b\beta_{y'}^{-1}$ and $d=ah^{-1}$, with at most two choices of $x$. All costs are $o(n^3)$. In particular no estimate on the number of square roots of any element has entered.

The map $y\mapsto b$ is injective on the physical support of $x$. Hence we just bounded the sum of $|hS_x\setminus S_x|$ under the masks in (4) by $o(n^3)$. Equality of the two cardinalities $|hS_x|=|S_x|$ proves (4). Combining (3),(4) by first fixing a tolerance and then shrinking it gives $o(nm)$ pairs $(x,h)$ with $a,r\in A$.

Finally each pair counted in (2) admits at least one such $(x,h)$, since we can take $d=a r^{-1}a$, a representative $x$ of that label, and $h=a^{-1}r$. The pair $(x,h)$ recovers $a,r$. This proves (2). The proof does not need almost all columns to be singletons or the existence of many doubled columns.

## 4. Consequences and limits

The prediction (1) and two coverage tests (2)–(3) in [domino groups](domino-groups.md) alone exclude a subcubic near-half sequence. Apply §§2–4 there to construct (1) above, then §§1–3 here. In the fixed-tolerance version, fix $\eta>0$. There exist $\delta,\epsilon,c>0$ such that a table having at most $\delta n^4$ prediction mistakes, and counts at least $\eta n$ outside at most a $\delta$ fraction of the four-letter keys for each shape, has at least $cn^3$ four-sets when its density is at least $1/2-\epsilon$ and $n$ is sufficiently large. Otherwise taking the tolerances to zero would give the forbidden sequence.

There is also a direct statement about group charts. For some absolute $\xi>0$, any representation (1) on at least $|E|-\xi n^2$ cells with one injective map and $|L|\le(1+\xi)n$ implies at least $\xi n^3$ configurations if $|E|\ge(1/2-\xi)n^2$ and $n$ is sufficiently large. It suffices that the injective map be defined on all but $\xi n$ vertices of its axis, deleting incident cells there first. Indeed any axis can be made the output by rearranging (1) with inversions and permutations. Injection gives the lower bound $(1-\xi)n$ on the order. The proof is sequential and does not give a practical value for $\xi$. The order restriction in this argument is removed by [chart compression](chart-compression.md) and [missing pivots](missing-pivots.md). The possibility of large fibres on **all three** axes is not covered.

[DATA] [Finite checker](code/check_codex_reflection_cube.py) also generated 1,360 partial Latin boards with both physical input multiplicities allowed. At 15,611 doubled steps it checked the inverse parametrization and the charge from every failed shift. There were 10,903 row and 26,098 column charges, 5,731 first and 1,670 second missing-incidence charges, all within the four load bounds of §3. These checks concern finite identities and counting, not the limiting contradiction.
