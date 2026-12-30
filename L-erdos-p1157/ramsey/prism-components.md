# Growing a prism family through whole components

[PROOF, provisional hand proof] The starting point is the finite pruning of [mixed incidence §2](mixed-incidence.md). The component ordering and the use of padding were suggested by the different construction in [swap rims §5](../swap-rims.md). Here the input is a diverging second moment of actual triangles with holes. The construction permits collisions. This gives a linear range of **exact** sizes without requiring the moment to grow as a power of the order or even faster than a logarithm.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$. Keep any list of distinct occurrences
$$
      (a,j,t),\quad (i,b,t),\quad(i,j,c)
$$
with all three pairs $ab,bc,ac$ missing in $E$. Define
$$
       m=m(a,b,c),\qquad M=n^{-3}\sum m^2,\qquad
       L=\lfloor M/4096\rfloor.
$$
Assume $M\to\infty$. Write $A_e(E)$ for the number of unordered sets of $e$ distinct cells on exactly $e+3$ vertices. Then simultaneously for $e=6$ and $9\le e\le |E|/n-4$,
$$
  \boxed{\quad A_e(E)\ge \frac{n^3 M}{16e^2}\binom{L}{k},\qquad
    k=\min\{\lfloor L/2\rfloor,\max(0,\lfloor(e-12)/3\rfloor)\} .\quad} \tag{1}
$$
For existence on **at most** $e+3$ vertices the range is $e=6$ or $9\le e\le |E|$, with no density floor needed. All assertions are for sufficiently large $M$. The moment is that of the kept list. The last padding edges may come from anywhere in $E$. There is no assertion here at seven or eight.

## 2. A record graph at one label

Use the records and slots of mixed incidence §§1–3. At fixed $b$, write $I$ for the central indices $i$ with $(i,b,t_i)\in E$, and $J$ for internal labels $j\ne b$. An incidence consists of a root $(a,b,c)$ and a pair $(j,i)$ of indices. Each of $i,j$ specifies the other at a fixed root. At fixed $b$, either one of $i,j$ together with any one of the opposite index, $a$ or $c$, specifies the incidence uniquely.

A record is an unordered pair of incidences at a common root. Use only roots with $m\ge M/2$. By mixed incidence (2)–(3) after pruning there are at least $3n^3M/32$ records, and each used slot has at least $M/64$ incident records. Here the four slots at $b$ are the pair of $J$ indices, the pair of $I$ indices, and the two mixed pairs using indices of different incidences. In brief, $\sum m\le n^3$ since $b,j,i$ identify an occurrence. Discarding lower roots and equal incidences leaves at least $n^3M/8$ records. Each of at most $2n^3$ slots pays for removal of fewer than $M/64$ records at most once.

Use as seeds all the surviving records at labels with at least $n^2M/32$ surviving records there. This keeps at least $n^3M/16$ seeds. Fix one seed and its label $b$ for the following construction.

For any collection of incidences at $b$ let $k_0$ denote their distinct number, $I_0,J_0$ the two used index sets, $A_0,C_0$ the sets of outer rows and symbols. For a nonempty collection its number $d$ of distinct actual cells and number $v$ of used vertices satisfy
$$
 \begin{split}
 d&=2k_0+|I_0|,\qquad
 v=1+|A_0|+|C_0|+|J_0|+2|I_0|,\\
 v-d&=1+|A_0|+|C_0|+|J_0|+|I_0|-2k_0 .                           \tag{2}
 \end{split}
$$
Indeed the holes at $b$ separate all outer rows and symbols from central rows and symbols. An arm $(a,j,t_i)$ recovers $i$ from $b,t_i$, and an arm $(i,j,c)$ already gives both indices. Thus each arm identifies its incidence at this $b$. The two kinds of arm cannot coincide and the middle cells are counted once per central index. This remains exact through all collisions.

Make a graph on records at $b$ by joining any two that share their $J$ pair or their $I$ pair. The following observations apply to any subfamily in which every used slot of these two types has degree at least two.

* Start with one record. It has $d=6,v=9$. Add a record sharing one pair with a previous record. With two new incidences the last line of (2) increases by at most $2+2-4=0$. With one new incidence the root is already present and at most one new index is used, so the change is at most $1-2=-1$. With no new incidence nothing changes.
* For a union of any nonempty collection of **whole** components, $v-d\le1$. Indeed each used root has at least two incidences, so $|A_0|+|C_0|\le k_0$. Each used index appears in at least two distinct incidences. Its pair is used at least twice and at one slot a fixed root gives at most one record. Thus $|I_0|+|J_0|\le k_0$. Apply (2) directly to the whole union. Components need not be disjoint in indices or cells.
* After exhausting a component one can therefore start any other component. The first new record increases $v-d$ by at most two, by (2) with up to two new root coordinates and four new indices for two new incidences. For one new incidence both root coordinates are old, and the increase is at most zero. Follow any connected order within each component, starting with the seed in its own component. Every nonempty prefix has $v-d\le3$.

## 3. Protecting the final choices

Before growing the graph make all of the following choices deterministically given the seed, breaking ties in a fixed order.

1. Choose $L+4$ further incidences at its root. They have pairwise fresh $J$ and $I$ indices. Set aside the first $L$ for the binomial factor and the last four for padding.
2. Choose three more records through the seed's $I$ pair, with fresh $a,c$ and fresh $J$ indices, successively avoiding all previous choices. Each avoided $a$ or $c$ costs at most one choice at this slot, by fixing one of its $I$ indices. Each avoided $J$ costs at most two choices. This leaves enough options since $M/64-2(L+4)-O(1)\to\infty$.
3. Choose an extra central cell at $b$ with a fresh $I$ index. This is possible already from the $m\ge M/2$ incidences of the seed root.

Forbid just the new indices and new outer coordinates chosen in these steps. There are at most $2L+21$ forbidden items, tagged by type $I,J,A,C$. They do not include any seed item. In the graph at $b$ retain the records avoiding every forbidden item. At most $n^2$ records are lost per item, since each specified coordinate fixes at most $n$ incidences, each of which has at most $n$ partners. Consequently at least $n^2M/64$ records remain for sufficiently large $M$. At each surviving pair slot at most two records per forbidden item are lost. For a $J$ pair, a forbidden $I$ can occur as the partner of either label, and for an $I$ pair use the dual rule. A forbidden outer coordinate fixes the root via either fixed index. The minimum used pair degree is at least $M/64-2(2L+21)>2$ for large $M$.

Thus §2 applies starting at the seed. The full graph uses at least $nM/32$ distinct incidences by the bound of $n$ possible partners. Its total cell count exceeds $3n$ for large $M$.

## 4. Every size in the stated interval

For $e=6$ use the seed alone. For $9,10,11$ add respectively one triangle at its root, a fresh record through its $I$ pair, or a fresh record through a mixed slot as in mixed incidence §3. These increments are respectively $3,4,5$ in both cells and vertices. At a mixed slot the new $I,J$ are partners of the two fixed indices, so avoiding the finitely many old coordinates forbids only a bounded number of choices. No reserve is needed in these four cases.

For $12\le e\le3n$ take the connected order after §3, and for each nonempty prefix put
$$
           h=3-(v-d)\ge0,\qquad W=d+\lceil h/2\rceil .
$$
Initially $W=6$. At each step at most six new cells occur and $h$ increases by at most that many, since vertices are never lost. Hence $W$ increases by at most nine. It ends above $3n$. Stop immediately before the first crossing strictly above $e-3k-6$, which is at least six. Then
$$
                       6\le e-3k-W\le14 .
$$
Choose any $k$ of the first $L$ reserved incidences. Express $e-3k-W=3x+4y$ with $0\le x\le4$, $0\le y\le3$, possible throughout the displayed nine integers. Add $x$ of the four reserved triangles and $y$ of the three reserved records at the fixed pair of central indices. By protection and (2) these additions increase both counts by exactly $3k+3x+4y$. The remaining cell budget is $\lceil h/2\rceil$, with the same slack $h$.

If $h$ is odd add the extra central cell. It shares just $b$ and uses two fresh vertices, spending one unit of slack. Spend the remaining even slack in units of two by adding vertex-disjoint edges, fresh also from the entire construction. For the exact-size range this is possible greedily. The number of vertices already used is at most $e+3$, and each vertex rules out at most $n$ cells, so $(e+3)n<|E|$ throughout that range. Also $M\le |E|/n$ since $m\le n$ and each central edge supports at most $n$ occurrences, so the range grows. The same proof of (1) works up to $e\le3n$ whenever any $e+3$ vertices meet strictly fewer than $|E|$ cells. This gives exactly $e+3$ vertices. For the at-most version after the odd adjustment, any unused cells suffice since each raises $v-d$ by at most two. At $e>3n$ any $e$ distinct cells suffice.

Finally an ordered pair of opposite arms from different incidences of the seed, say $(a,j_1,t_1)$ and $(i_2,j_2,c)$, determines the seed. Recover $t_2$ from $a,j_2$, then $b$ from $i_2,t_2$, and $i_1$ from $b,t_1$. All other seed data are now fixed. Thus a final set has at most $e^2$ possible seeds. For each fixed seed its reserve and the prefix are deterministic and the selected subset of $k$ reserved triangles is recovered by the presence of their central cells. The extra central cell is different and no disjoint padding touches $b$. This proves (1).


## 5. Conditional applications

* Under the half-regime hypotheses $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for **either** centre bit, [root incidence §4](../root-incidence.md) supplies $M\to\infty$ for all occurrences with both labels in any set $S\subset Y$ of density at least a fixed $\rho>0$. Apply (1) inside the table restricted to labels in $S$, which has at least $(\rho/2-o(1))n^2$ cells by the degree estimates. The original holes persist. For any fixed $\varepsilon>0$ the sum of the ambient degrees on at most $(\rho-\varepsilon)n+3$ vertices is at most $(\rho-\varepsilon)n^2/2+o(n^2)$, since the total absolute degree error from $n/2$ on the three parts is $o(n^2)$. Thus the last padding condition of §4 holds. There are exact examples simultaneously at $6$ and throughout $9\le e\le(\rho-\varepsilon)n$ there, and at-most examples up to its full size. This application uses the indicated one-sign input, without a lower bound on the rate of divergence of $M$.
* Under the occupied sign $K_+^Y=o(1)$, after deletion of any $.0893$ fraction of the actual cells one can take $\delta=.45$ for large orders. By [matching quarter §§1,7](matching-quarter.md) the surviving **set** of original high-score occurrences has $M/v_*^{1/(5\cdot10^{11})}\to\infty$, uniformly in those deletions. Indeed take any fixed multiplier in the surviving excess and use $m_R^2\ge C_*v_*^\gamma(m_R-C_*v_*^\gamma)_+$, using a common positive reserve from the strict inequality in the host conversion or (10) of that note. Increase the fixed multiplier. The surviving table has at least $(.45535-o(1))n^2$ cells while $.91n+3$ vertices meet at most $(.455+o(1))n^2$ ambient cells by the same degree calculation. Thus (1) gives a count in the entire linear interval $9\le e\le .91n$ and also at six. In particular any prescribed sequence of sizes in this range with total at most $.0893|E|$ can be packed edge-disjointly by successive deletion. There is no vertex-disjointness requirement. For the at-most version one may use any prescribed sizes $6$ or $\ge9$ of that same total.
* The two previous conclusions use different hypotheses for robustness. With both bits vanishing the large-size counts of swap rims may be much stronger, and that method permits a different ambient density assumption. Its lower endpoint need not be compared to $v_*^\gamma$ to get the interval here. This argument requires a triangular moment, which was not assumed for a general positive-density host there.

The count within the original short range can still use [entropy centres (14)](entropy-centres.md). In (1) the binomial factor stops increasing after order $M$ and the disjoint padding cells need not lie on triangles. No gain in the four-cell problem follows just from permitting collisions.

## 6. Finite tests

[DATA] [Checker](check_prism_components.py) on eight partial Latin boards built from disjoint blocks of binary addition at a shared central label, with private matching cells for padding. These small boards test the local hypotheses directly, not the numerical lower bound on $M$. In one of the initial small graphs the reserve left a singleton slot. The tests now take the two-core after blocking (14 records removed across the tests) and check that the seed and both minimum pair degrees survive. The asymptotic proof uses the direct loss bound of §3 instead. There were 190,464 seed decodings, 371 components and 73,019, 810, 2,975 record additions with zero, one and two new incidences respectively. The tests produced 21,196 exact supports, including all sizes from 12 to 220 on every board and 37 uses of odd slack. They check the recovery of the reserved subset as well as both cardinalities. The counting argument and asymptotic input lemmas are hand proofs.

