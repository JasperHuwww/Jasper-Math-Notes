# Locating every surviving witness inside one additive table

[PROOF, provisional hand proof] We strengthen the examples of [star tails §§1–3](star-tails.md) by restricting all three base words to a common linear code. This gives an exact description of the witnesses, and a matching lower bound even for dense subsets chosen with complete access to the actual vertices. It yields a quantitative limitation on reducing the count by deletion.

## 1. Parameters and an elementary packing

For $0<\epsilon<1/2$ and an integer $l\ge1$ put
$$
      k=2\lceil2l^2/\epsilon^2\rceil,\quad
      s=\lceil\log_2(4k/l)\rceil,\quad m=2^s,\quad M=2^{2l}.
$$
There is a binary linear subspace $C\subseteq(\mathbb F_2^s)^k$ of cardinality $M$ in which different words agree in **fewer than** $2l$ positions. Indeed take a linear map on $\mathbb F_2^{2l}$ with all $ks$ by $2l$ entries independent fair bits. On each fixed nonzero input the output is uniform. As in [star tails (3)](star-tails.md) the probability of at least $2l$ vanishing positions is at most $(e/8)^{2l}$. A union bound over the $M-1$ nonzero inputs is strictly below one. This also ensures injectivity. No uniformity of any projection of the chosen code is required.

## 2. A full table with a prescribed coarse law

Use $C$ on all parts as base, with triples $(i,j,i+j)$ using binary addition. At every base vertex use $k$ independent internal points of [three stars §2](three-stars.md), each for the group base $\mathbb F_2^s$ with third point the sum. Allow $p\ge0$ additional binary bits at each vertex with triple sum zero. At each base triple impose the original equations independently at every position. Write
$$
             b=2^{k(3m-1)+p},\qquad n=Mb .
$$
Unique completion holds because the missing base word is the sum of the two supplied words and the code is linear. Thus the host is a full Latin table. At any base cell the word of colours $w$ is uniform even after fixing one of the three internal points. Take the two marks of (2) in star tails, with the same $k,l$. Each has density $\delta\ge1/2-\epsilon/2$ and so does its restriction to each base cell and each internal matching.

In either mark every four-set on at most seven points lies above just **one** base cell. To see it, read this four-set as a matched square in one orientation, as in [three stars §5](three-stars.md). If the two base cells on the matched diagonal are different, their first-axis words agree in fewer than $2l$ coordinates. On every other coordinate the two crosses have opposite colours by [three stars (5)](three-stars.md). This contradicts the required $2l$ agreements inside one tail. When the base cells are identical the two crosses necessarily use that very same base cell by Latin completion. This works at every pivot.

## 3. The full local table is additive

The whole Latin table over a fixed base cell is an isotope of binary addition of order $b$. This is slightly stronger than splitting into single-colour subtables. In one position write the two selected row bits as $(a,c)=(x^Y_j,x^Z_s)$ and the two column bits as $(e,d)=(y^Z_s,y^X_i)$ in the notation of [three stars](three-stars.md), where the local base symbols $i,j,s$ are now fixed. The two selected label bits are
$$
            (c+a+d,e+a+d)=(a+c,a)+(d,e+d).                     \tag{1}
$$
Both maps on the right are invertible. Every remaining coordinate is already an independent three-bit additive equation after replacing the potential at each point by its star at the fixed cell. These replacements are bijections. Take products of the identifications, including the padding bits.

Thus every four-set within either mark spanning at most seven points is a Pasch on exactly six. Let $\mathcal A$ denote the chosen tail in $\mathbb F_2^k$, and put
$$
        \alpha=\Pr\{u,v,w,u+v+w\in\mathcal A\},
$$
where $u,v,w$ are independent uniform words. For an ordered matched pair sampled uniformly above one fixed cell the law of the four words is exactly this law. Indeed the equal-base branch in [star tails §4](star-tails.md) applies independently to each coordinate. It also follows directly from (1). By conditioning on the sum of the first two words and using Cauchy, $\delta^4\le\alpha\le\delta^3$. For the chosen mark the ordered count including repetitions at each pivot and the unordered count are respectively
$$
           Q=\alpha n^3/M,\qquad
           N=P=\tfrac14(\alpha n^3/M-\delta n^2).               \tag{2}
$$
There are $M^2$ cells with $b^3$ ordered pairs each. The subtraction is for the repeated marked edges. Each Pasch accounts for four nonrepeated ordered pairs at any specified pivot. The formulas also hold for any word set of diameter at most $k-2l$, with its own $\delta,\alpha$.

## 4. Every dense subset of the host

Take **any** set of at least $\eta n^2$ host entries, $\eta>0$ fixed. It is not required to be determined by the words or to lie in the two tails. A fraction at least $\eta/2$ of the $M^2$ cells have internal density at least $\eta/2$. By (1) and the finite abelian square count [abelian steps §1](abelian-steps.md) (partite tetrahedron removal), each such cell contains $\Omega_\eta(b^3)$ distinct Pasches as $b\to\infty$. The counts add, giving
$$
                        \Omega_\eta(n^3/M).                      \tag{3}
$$
In particular for $0<\eta\le\delta$ the minimum over such sets is $\Theta_\eta(n^3/M)$, by (2). The exact seven-point minimum is zero in this density range. The lower estimate is internal to these hosts. It does not impose this scale on arbitrary full Latin tables.

## 5. Sizes

For every large binary order $n=2^L$ take
$$
              l=\left\lfloor(\epsilon^4 L/700)^{1/3}\right\rfloor
$$
whenever at least one. Indeed $k\le5l^2/\epsilon^2$ and $m\le8k/l$ give $2l+k(3m-1)\le 700l^3/\epsilon^4$. Take the remaining $p=L-2l-k(3m-1)$ bits as padding. This works also for $\epsilon\to0$ provided $\epsilon^4 L\to\infty$. In particular at fixed $\epsilon$ we have $\log M=\Theta_\epsilon((\log n)^{1/3})$.

For arbitrary large order $n$ and a full host use the prolongation in [compressed stars §4](compressed-stars.md) with the first factor of order $N=2^{\lfloor\log_2 n/4\rfloor}$ from this construction, the second factor binary additive of order $N$, and the third odd cyclic of order $q$ as there. Mark by either tail on the first factor and discard the changed triples. Counts remain $O(n^3/M)$ and density at least $1/2-\epsilon/2-o(1)$. The lower bound (3) on the full host persists by applying tetrahedron removal to each original abelian product piece after deleting the changed cells as in [compressed stars §5](compressed-stars.md). One may now even count exact seven-point witnesses for that lower bound, since $q\to\infty$. This prolongation loses the assertion that every witness is a Pasch.

## 6. Preserving the six-point conclusion in arbitrary partial orders

A different padding argument suffices if the host may be partial. Given a large target order $n$, put $L=\log_2 n$ and $l=\lfloor(\epsilon^4 L/2000)^{1/3}\rfloor$, tending to infinity. Keep $k$ from §1, but use $m=5^{\lceil\log_5(4k/l)\rceil}\le20k/l$ and $M=5^D$ for any $\lceil l/2\rceil\le D\le l$. Use a random linear code over $\mathbb F_5$ of dimension $D$ and the same length and block size as prescribed by $k,m$. The union bound now costs at most $5^l(e/8)^{2l}<1$. The group at the base uses $s=i+j$ over the new code and the internal lists are still binary. In the other two orientations the Latin operations use subtraction on the base, which has no effect on the separation argument. No characteristic-two law was needed on the base in §§2–4.

Take
$$
     E=\lfloor L-D\log_2 5\rfloor,\quad
     p=E-k(3m-1),\quad n'=5^D2^E .
$$
The budget ensures $p\ge0$ for large $l$, since $3mk\le1500l^3/\epsilon^4$. Choose $D$ in the given interval so that $L-D\log_2 5$ has fractional part $o(1)$. Indeed $\log_2 5$ is irrational, so for each tolerance a bounded initial segment of the multiples is a net on the circle, and so is any translate of the segment. For a direct proof use the pigeonhole principle to find a nonzero multiple within the tolerance of an integer and iterate this step until circling once. Thus the largest gap in the allowed interval tends to zero, which allows approximation from the specified side.

Now $n'\le n$ and $n'/n\to1$. Use $n'$ actual vertices per part and add isolated vertices. Equations (2) hold with $n'$ and all witnesses are Pasches. The two mark densities are at least $1/2-\epsilon/2-o(1)$ and $\log M=\Theta(l)$. This gives the stretched exponential saving with no witnesses on exactly seven points for every sufficiently large partial order at any fixed density below half. Previously known binary additive examples with no exact seven alone do not control the number of six-point witnesses by this estimate.

If $D+E$ must be odd, restrict to even $D$ and require $L-D\log_2 5$ modulo two to be just above one, using the same argument. Then $n'\equiv2\bmod 6$, allowing the Steiner embedding in [three stars §7](three-stars.md) at the nearby order $3n'+1$.

## 7. A full host preserving the six-point conclusion at every order

In fact the construction of §6 has a partition into $n'$ disjoint transversals, so we can retain the six-point conclusion within marks of **full** hosts at any sufficiently large order $n$. This gives a second choice of host in §5 with a different behaviour of exact seven-point witnesses.

The base is an abelian group of odd order. For each fixed $a$, columns $i+a$ at rows $i$ give a transversal, since $2i+a$ is bijective in $i$. They partition the base. Inside each base cell we need a transversal partition only for that particular cell. In the additive coordinates of (1) use the binary vector space of dimension $E\ge2$ and an invertible linear map $U$ for which $I+U$ is also invertible. For instance take blocks of dimensions two and three with actions
$$
                 (x,y)\mapsto(y,x+y),\qquad
                 (x,y,z)\mapsto(y,z,x+y).
$$
Both have zero kernel and no nonzero fixed point, and every dimension at least two is a sum of twos and threes. The columns $Ur+c$ for row $r$ define a transversal for each $c$, giving the required partition. Carry it back separately through the three bijections for that base cell. No agreement of the bijections at different cells is needed. Number the internal transversals arbitrarily. For each base transversal and each internal number take the union of the corresponding internal transversals over its cells. This gives the asserted partition of the whole Latin table.

Prolong $n-n'$ of these disjoint transversals as in [compressed stars §4](compressed-stars.md), retaining both marks only on unchanged triples. Every witness in either mark is still a Pasch and still projects to one original base cell. Write $b=2^E$, so $n'=Mb$. A removed marked triple belonged to at most $b-1$ Pasches in its base cell. For example choose the other row in (1), which fixes the common additive step. Therefore the loss in either count (2) is at most
$$
                       (n-n')n'(b-1)=o(n^3/M).
$$
Thus the final number in each mark is $(\alpha+o(1))n^3/(4M)$ and its density is $\delta-o(1)$. Any fixed positive-density subset of the resulting **full** host has $\Omega_\eta(n^3/M)$ Pasches by restricting to the unchanged entries in §4. In particular for every fixed $\eta<1/2$ one can take these hosts so that the minimum number of Pasches and the minimum number of four-sets on at most seven points at density $\eta$ both have order $n^3/M$, while the minimum number on exactly seven points is zero.

This is compatible with a Steiner host on $3n+1$ points whenever $n\equiv 2\bmod 6$, with the two marked subfamilies from the crossing table. For this application the parity restriction on the approximate order $n'$ at the end of §6 is unnecessary.

## 8. Finite checks

[DATA] [Checker](code/check_codex_separated_stars.py) tested $606436$ local identities for the full additive operation including selected bits, and $392832$ projected ordered pairs at all three pivots of small linear codes over the fields of orders $2,3,5,7$. It checked the two numerical budgets and the integer union bound in 600 cases. At $\epsilon=1/3,l=2$, the two seeded linear maps into 144 positions of orders 512 and 625 gave at most one and zero zero positions respectively among all nonzero inputs. The small-code tests use the combinatorial distance requirement directly.

[Partition check](code/check_codex_star_partitions.py) verified the two required permutations in dimensions two through fourteen. Using actual entries of the original lift over an odd base of order three, it assembled 768 disjoint transversals, covering all 589824 cells. It also checked the boundary order four.

## 9. The extremal density for a range of vanishing budgets

Let $w(n)\to\infty$ with $w(n)=o((\log n)^{1/3})$. With a budget of at most $n^3 e^{-w(n)}$ four-sets on at most seven points, the maximum size of a partial Latin table of order $n$ is
$$
                          (1/2+o(1))n^2 .                        \tag{4}
$$
This remains true on requiring the partial table to lie in a full Latin table **and** every witness to be a Pasch. On $v$ vertices the analogous maximum in linear triple systems with budget $v^3 e^{-w(v)}$ is $(1/18+o(1))v^2$, even with the same six-point restriction. In the latter lower bound one may require containment in a Steiner triple system along $v=3n+1$ with $n\equiv2\bmod 6$.

For the upper bounds use [half cap §§1–3](half-cap.md). For the lower bounds fix any $\epsilon>0$ small before passing to the limit. The count from §7 lies within budget for all sufficiently large $n$, while the density is at least $1/2-\epsilon/2-o(1)$. Send $\epsilon$ to zero. On $v$ vertices take $n=\lfloor v/3\rfloor$, with up to two isolated points outside the tripartite construction, applying the saving at fixed $\epsilon$ directly to $w(v)$. The proof uses no monotonicity of $w$.

An analogous normalization holds for the sum of monochromatic counts of two disjoint marks. Under this same budget the maximum number of entries that can be coloured using two colours inside a full Latin table is $(1-o(1))n^2$. Both colours can be required to have the same size, by thinning. This says nothing about covering the very last entries with that budget.
