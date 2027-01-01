# Simultaneous resilience at the inverse logarithmic scale

[PROOF, provisional hand proof] This strengthens [terminal quadrangles §7](terminal-quadrangles.md) in both extremal regimes. [Robust ten](robust-ten.md) still gives a finite assertion for arbitrary tables.

## 1. Statement

Use either sequence of [polynomial proofs §§1,5](polynomial-proofs.md), including the subcubic half case with no extra size assumption, and its original degree floor $\delta n$. Put
$$
          L=\left\lceil 2+\log_2(2+K)\right\rceil .
$$
For **any** sequence $\epsilon_n\downarrow0$, after dropping $O_\delta(\epsilon_n n)$ vertices per part and $O_\delta(\epsilon_n n^2)$ entries there is a remaining table $T_0$ of minimum degree at least $\delta n/2$ with the following property. Put
$$
                      \rho_n=c_\delta\epsilon_n/L .               \tag{1}
$$
Under every further deletion of at most $\rho_n n$ vertices per part and $\rho_n n^2$ additional entries leaving minimum degree at least $\delta n/4$, the natural map of normalized group presentations from the smaller table to $T_0$ is an isomorphism for any common pins. In particular the same-axis equality relation on surviving vertices is exactly the original one of $T_0$. Every equal pair has proof length at most $(2+K)^C$ on the surviving entries, with $C$ uniform in the deletion.

One can use $\epsilon_n=1/\log(3+\log(3+n))$, for example. This permits $n^{2-o(1)}$ entries and $n^{1-o(1)}$ vertices throughout the full range $K=o(n)$. The quantified budget (1) is more precise. The baseline $T_0$ depends on the preliminary budget. At bounded $K$ compare the fixed subsequential resilience of [bounded octahedra §3](bounded-octahedra.md).

## 2. Why a strict refinement costs a factor of two

Consider any two nested restrictions obtained by $o(n^2)$ entry and $o(n)$ vertex losses and having minimum degree at least $\delta n/4$. The same assumptions apply to both, including the upper bound on the ordinary count by monotonicity before normalization. By [terminal quadrangles §6](terminal-quadrangles.md), each normalized presentation is a finite group of order $O_\delta(K)$ and its three physical generator laws are close to uniform after normalization. Choose the same two pins surviving in both. The inclusion of generators induces a homomorphism **from the smaller table's group to the larger table's group**. The surviving generators cover more than half the latter group, since deletion loses only $o(1)$ physical vertex mass. Thus the homomorphism is onto. A failure of isomorphism at least doubles the order on the smaller table.

These facts hold uniformly in the stated vanishing budgets for all sufficiently late terms. Otherwise choose a violating pair on a subsequence and apply the same proof to that subsequence. The order and same-axis equalities are independent of pins, by the normalized presentation description. More elementarily the cyclic substitutions $x\mapsto a x b^{-1},y\mapsto b y c^{-1},z\mapsto c z a^{-1}$ preserve the relations and can normalize any two prescribed values on different parts while preserving all same-axis comparisons.

## 3. Accumulating losses without losing the degree floor

Write $\epsilon=\epsilon_n$. For a set $D$ of original entries with $|D|\le\epsilon n^2$ define $U(D)$ by deleting $D$ and also removing all vertices incident to more than $\delta n/4$ entries of $D$. This rule is monotone. It removes at most $4\epsilon n/\delta$ vertices per part and costs at most $(1+12/\delta)\epsilon n^2$ entries in total. Every survivor retains degree at least $\delta n-\delta n/4-8\epsilon n/\delta\ge\delta n/2$ for large $n$ by Latin uniqueness. The conclusions of §2 apply simultaneously to all these tables and all the intermediate tables below.

Start with $D$ empty. If some permitted further restriction $V$ of $U(D)$ as in §1 fails the group assertion, adjoin to $D$ all additionally erased entries and all **original** entries incident to its additionally erased vertices. This costs at most $4\rho_n n^2$. The new $U(D)$ is a subtable of $V$ since each newly erased vertex had original degree at least $\delta n$. By §2 its order is at least twice the preceding order. This step uses a fresh canonical pruning from the original degree data. Iteratively applying only a fixed degree threshold to the current table would not justify the same conclusion.

The number of strict doublings is at most $\log_2(C_\delta(2+K))$ for some fixed $C_\delta$ by the simultaneous group bound. Choose $c_\delta$ in (1) so that $4c_\delta(1+\log_2(C_\delta(2+K)))\le L$ for all $K\ge0$. There is then enough budget for even one more step than this bound. Hence the process halts and yields $T_0$. The polynomial length assertion applies uniformly by §4 of polynomial proofs.

## 4. A metric statement and disjointness

Give the surviving physical vertices of $T_0$ any values $g_x$ in a group with bi-invariant (finite) distance. Put $e_{xyz}=d(g_x g_y g_z,1)$, $D_*=(2+K)^C$. On any one axis sample a uniform vertex $v$ and a uniform $v'$ in its equality class. For every $t\ge0$,
$$
 \Pr(d(g_v,g_{v'})>D_*t)
    \le C_\delta\,\rho_n^{-1}\Pr_{xyz\in T_0}(e_{xyz}>t).           \tag{2}
$$
In fact let $b$ count the bad entries. For $b\le(\delta/16)\rho_n n^2$, drop the vertices incident to more than $\delta n/8$ bad entries and the remaining bad entries. The surviving degree is at least $\delta n/4$ for large $n$. Both sampled marginals are uniform, so the exceptional probability is $O_\delta(b/n^2)$. In the other range the right side of (2) can be taken at least one. Integrating gives the analogous $p$th power inequality with additional factor $D_*^p$ for any $p>0$. The bound also applies up to an extra constant for any same-class pair law whose two marginals have bounded density relative to uniform. Individual small classes need not have the same quantitative estimate.

For each fixed equal pair, successively remove all entries used in a proof. This gives at least
$$
              1+\left\lfloor
                 \min(\delta n/4,\rho_n n^2)/D_*
                \right\rfloor
$$
proofs with disjoint entry supports. Thus for $K=n^{o(1)}$ and $\epsilon_n=n^{-o(1)}$ this number is $n^{1-o(1)}$ simultaneously as a lower bound for each pair. The disjointness refers to proofs for a fixed pair. For simultaneous disjoint fans at many different endpoints see [eight fans](eight-fans.md).
