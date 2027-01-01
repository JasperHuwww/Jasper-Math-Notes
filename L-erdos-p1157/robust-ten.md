# Finite deletion stability of short proofs

[PROOF, provisional hand proof] The input is [eight-ten (1)](eight-ten.md). Neither extremality nor freeness nor a uniform bound on $K$ is needed here. There are two useful partitions. The first retains a linear bound in the packing number for the length of the proofs. The second retains Latin predictions.

## 1. Statement

Take a nonempty partial Latin table $T$ on parts of size at most $n$, minimum degree at least $\delta n$ and $K=\mathcal N_T/n^4$. Use the physical cyclic relators and fix $0<\epsilon<\delta/4$. Put
$$
     M=\left\lceil K(2/\delta)^{16}\right\rceil,\quad
     L=3M,\quad g=\epsilon/(32L),\quad B=2^{14} L^4/g,\quad
     \eta_0=g,\quad \eta_i=\eta_0 B^{-i},
     \qquad \rho=\eta_L^2/16 .                                    \tag{1}
$$
There is a restriction $T_0$ obtained by dropping at most $\epsilon n$ vertices per part and $\epsilon n^2$ entries in total, of minimum degree at least $(\delta-\epsilon)n$. It has a partition $\mathcal P$ respecting the parts, with at most $M$ classes on each, of sizes at least $\eta_L n/2$. Every represented triple of classes has at least $\rho n^2$ actual entries. In the following assertion $T'$ can be **any** further restriction obtained by removing up to $\rho n$ vertices per part and $\rho n^2$ further entries, subject to minimum degree $\delta n/2$ on the retained vertices.

* For any two retained members of one class, their difference has a proof of length at most $4+100M$ on $T'$.
* Two members of different classes on the same axis have distance greater than ten even on $T_0$.

The second assertion does not say that the classes are distinct in the universal group. However, the presentation on the at most $3M$ class symbols with the represented triples as relators is isomorphic to that on $T_0$, and also to that on every $T'$. The isomorphisms respect all surviving symbols. Every class and every triple type survive, as checked below. For a terminal partial Latin version see §4.

## 2. Selecting the partition

For each retained table $V$ consider the graph of within-axis word distances at most ten, and its partition $\mathcal C(V)$ into connected components. Under restriction the partition can only refine on surviving vertices, since each proof is also a proof in the earlier table. Whenever the degree floor is $\delta n/2$, using the original upper bound on $\mathcal N$ in eight-ten shows there are at most $M$ components on each axis. Their word diameters are at most $20M$ as in [bounded octahedra §1](bounded-octahedra.md).

Start with $U=T$ and one class per part. At stage $i$ we have a partition $\mathcal P$ of $U$, coarser than $\mathcal C(U)$, with every class of size at least $\eta_i n$. Ask whether some restriction $V$ of $U$ has all of the following properties.

* It drops at most $\eta_i n/8$ vertices per part and reduces each surviving degree by at most $4g n$, including losses to dropped vertices.
* Some class of $\mathcal P$ contains two components of $\mathcal C(V)$ each of size at least $\eta_{i+1} n$.

If so, take such a $V$, remove all its components of size below $\eta_{i+1}n$, and use the surviving components of $V$ as the new partition. It is coarser than the components after the removal. Every former class retains at least one component, since the total removed from it is at most $(\eta_i/8+L\eta_{i+1})n$. The class count strictly increases. The extra degree loss on this removal is at most $L\eta_{i+1}n$ by linearity. Thus this step drops at most $\eta_i n/4$ vertices per part, reduces each surviving degree by at most $5gn$, and costs at most $6g n^2$ entries including all discarded vertices. The sum of these budgets over the steps is smaller than the loss allowed in §1. In particular every intermediate graph used has the stated degree floor. There are fewer than $L$ steps, by the class count. Fix a terminal stage $i$, and put $a=\eta_i$, $b=\eta_{i+1}=a/B$.

## 3. Restoring even individual vertices

Let
$$
                 \alpha= ag/(128L^3),\qquad Lb=\alpha/128 .
$$
Repeat the following two operations until neither applies.

* Delete all remaining entries of a nonempty triple type of $\mathcal P$ currently having fewer than $\alpha n^2$ entries.
* Delete any vertex that has lost more than $gn$ entries to **type deletions** alone.

Each type is charged at most once, even though a type can become small because of earlier vertex deletions. The first operation costs at most $L^3\alpha n^2=ag n^2/128$. It triggers at most $an/128$ vertex removals on each axis. By linearity this loses at most $an/64$ further degree at each survivor. The resulting $T_0$ meets the budgets of §1, even including the steps of §2. Every class has size at least $an/2$ and every remaining type has at least $\alpha n^2$ entries. Each class occurs since every vertex has positive degree.

Take $T'$ as in §1. Temporarily drop from it any vertex which lost more than $gn$ to the $\rho n^2$ additional entry removals alone, and call the result $W$. At most $\rho n/g$ vertices per part are temporarily dropped. Thus from the terminal $U$ to $W$ the vertex loss per part is at most $(a/128+\rho+\rho/g)n$ and the degree loss per survivor at most
$$
                (2g+a/64+2\rho+2\rho/g)n .
$$
These are within the two tests of §2 since $\rho\le b^2/16$ and $a\le g$. Every retained type of $T_0$ still has at least $\alpha n^2/2$ entries on $W$, because $4\rho+3\rho/g\le\alpha/2$. All these estimates hold with the original denominators, even when some budgets are below one.

In each class exactly one component of $\mathcal C(W)$ has size at least $bn$. Existence follows from size and at most $L$ components, uniqueness from the terminal test. Call these the major components. All other components of $W$ together have size at most $Lb n$. Every retained type has an entry with all three vertices major, since $Lb<\alpha/2$.

Now fix any vertex $x$ of $T'$, **including** the temporarily dropped vertices. It has at least $\delta n/2$ entries, and at most $(2\rho/g+Lb)n$ of those can touch a nonmajor partner. Choose an entry of $x$ with two major partners and a major entry of its type. Thus $x$ can be compared at cost $2+40M$ to a major vertex in its own class. In fact for a pair $x,x'$ of the same class we get a bound $4+100M$ by two such comparisons and a path inside the major component. For each of the two vertices the comparison to its major representative uses two actual cells and two paths. Those paths are in $W$. A proof of length $4+100M$ therefore holds in every $T'$, without needing any of the temporarily dropped vertices as internal path vertices. The separation of different classes follows from refinement in §2. This proves §1 with the displayed pair bound.

## 4. Latin and group versions

Retain the complete list of represented triple types on the partition $\mathcal P$. We proved that every type survives on $T'$ and that every pair within a class is equal in its physical presentation. Thus the quotient presentation on these types is isomorphic to the physical one, with all identifications witnessed in the original cyclic convention. This works also after pinning a surviving vertex on each of two parts.

On this fixed list perform just the two merging operations of [bounded octahedra §1](bounded-octahedra.md). They are independent of $T'$. The terminal partial Latin table now has no quadrangle discrepancy, and each of its represented cells still has at least $\alpha n^2$ entries on $T_0$. On $T'$ use (1) there with initial cost $4+100M$ and at most $L$ updates. The terminal partition need not satisfy the ten-separation assertion across its classes. When the terminal table is full, the normalized presentation is exactly its finite group and all its classes are the true equality classes by §2 there.

For bounded $K$ and fixed $\delta$, a fixed deletion budget gives fixed resilience and fixed proof length. For growing $K$, the displayed choice gives $\log(1/\rho)=O_{\delta,\epsilon}((1+K)\log(2+K))$. In particular $K=o(\log n/\log\log n)$ permits $\rho=n^{-o(1)}$ for fixed $\epsilon,\delta$. The estimate concerns simultaneous robustness, with no assertion of a lower power-law rate for $K$ in arbitrary free tables.
