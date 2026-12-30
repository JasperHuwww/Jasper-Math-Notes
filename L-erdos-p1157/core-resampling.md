# Strict improvement at every fixed interior quadratic budget

[PROOF, provisional hand proof] The following supersedes the restriction $r<1/13$ in [singleton classes](singleton-classes.md). We use [ambiguity cost §§1–8](ambiguity-cost.md) and a second application of the conditional sampling argument of [companion pairs §6](companion-pairs.md). We do not need the commutation lemma, the checkerboard model or a Steiner system.

## 1. Statement

Let $E$ be an order-$n$ partial Latin table of density tending to $1/2$. Let $N$ count the unordered sets of four cells on at most seven points. For each fixed $0<b_0<1/8$ there exists $\epsilon(b_0)>0$ with the following property. For $\limsup N/n^2\le b_0$, the log covering number in bits per $n^2$, at some relative edit radius tending to zero, has upper limit at most
$$
             \frac{(3-\sqrt{9-64b_0})^2}{128}-\epsilon(b_0).        \tag{1}
$$
This has the uniform family interpretation of [class records §4](class-records.md). We get no explicit rate for $\epsilon$ and no improvement here in the leading coefficient as $b_0\downarrow0$.

## 2. Equality data

Suppose the record filling cost of ambiguity cost approaches the bound without $\epsilon$. By monotonicity we may suppose $N/n^2\to b_0$. Set $r=(3-\sqrt{9-64b_0})/4$, strictly between zero and one half. Use the paired subsets
$$
                     A=X_1,\qquad B=Y_1,\qquad C=Z_1
$$
of sizes $(r+o(1))n$, with complements $X_0,Y_0,Z_0$ up to $o(n)$ exceptions in each part. Write $F,G,H$ for the three Boolean shadows on $XY,XZ,YZ$. We specify precisely the inputs used from ambiguity cost.

* The shadows have cut discrepancy $o(1)$ from half, and the two crosses of an angle are opposite up to $o(n^3)$ exceptions, by [half cap §7](half-cap.md). Thus at all but $o(n^2)$ actual cells the flip with that initial cell holds at each of its three vertices with $o(n)$ exceptions. All degree estimates on fixed parts hold to error $o(n)$ at all but $o(n)$ vertices.
* Cells with exactly two paired vertices have total count $o(n^2)$. In the core $A,B,C$ almost all the cells form prescribed Pasches on the actual paired classes of size two. Descending these Pasches gives a partial Latin table of density tending to half with $o(n^2)$ witnesses. The incidence sets of this lift on the core rectangles differ from the original shadows there by $o(n^2)$ pairs.
* Write $x'=P_X x$ on $X_0$, where $P_X$ preserves $G$ in measure and complements $F$ on $B$ in measure, and $P_Y$ preserves $H$ on $Y_0$. Extend these involutions by fixing exceptions. At almost every type $001$ cell $(x,y,c)$, with $c\in C$, the actual Pasch contains $(x',P_Y y,c)$ and $(x',y,\bar c)$ where $\bar c$ is the mate of $c$. In particular $F(x,y)=F(x',y)=1$ there.
* Within each paired class the two incident shadow neighbourhoods have distance $o(n)$.

All statements with a vanishing fraction refer to the full denominators of their arities. Since $r$ is fixed, the sets of interest below are dense on those denominators.

## 3. Comparing two paired columns on a common strip

Take the positions $(x,t)\in X_0\times Z_0$ carrying an actual cell $(x,b,t)$ with $b\in B$. There are $(r(1-r)/2+o(1))n^2$ by the cut on $X_0\times B$ and the negligible two-paired types. We may require
$$
                      (x,b,t),\qquad (x',b',t),\quad b,b'\in B     \tag{2}
$$
outside $o(n^2)$ exceptions. Indeed the positions $x,t$ of type $010$ are invariant under $P_X$ in measure. One proof is that almost all $010$ cells are on their prescribed Pasch, with the opposite row given by the **other** involution $Q_X$ preserving $F$ (ambiguity cost §8). Their projection on $X_0\times Z_0$ is
$$
                  G(x,t)G(x,Q_Z t)+o_{L^1}(1),                    \tag{3}
$$
where $Q_Z$ here denotes the involution paired with $Q_X$ in those Pasches, preserving $H$. This is ambiguity cost (9) with permuted parts, taking the product on the symbol side. For the converse in (3), two hits in the same row at these symbols give both crosses apart from $o(n^2)$ errors by their $H$ agreement and injectivity. Only $o(n^2)$ cells of type $000$ lie in witnesses. Thus (3) follows, and is invariant since $G$ is $P_X$ invariant. This uses just the first identity of ambiguity cost §9.

Furthermore $b,b'$ belong to different paired classes almost always. Indeed $F(x',b)=0$ apart from $o(n^2)$ errors and its value is the same at the mate of $b$. Each pair $(x',b)$ has multiplicity at most one. Every actual cell in either role of (2) also has multiplicity at most one. We use uniform sampling on the retained positions, so vertex atoms are $O_r(1/n)$, and the pairs $(x,b),(x',b'),(t,b),(t,b')$ have atoms $O_r(1/n^2)$.

Define the core sets
$$
 S=\{c\in C:G(x,c)=1\},\quad R=\{a\in A:G(a,t)=1\},
 \qquad I_b=\{a\in A:F(a,b)=1\},\quad J_b=\{c\in C:H(b,c)=1\}.
$$
Use the analogous sets at $b'$. We claim that for almost all (2),
$$
       |(J_b\triangle J_{b'})\cap S|=o(n),\qquad
                   |J_b\cap S|=(r/4+o(1))n.                      \tag{4}
$$
For the first claim take the actual cell $(x,y,c)$ at $c\in S$. In measure it is of type $001$ and the prescribed $(x',P_Y y,c)$ is available. The two flips at $x,x'$ compare $H(b,c),H(b',c)$ to $1-H(y,t),1-H(P_Y y,t)$ respectively. The latter agree since $P_Y$ preserves $H$. There are at most $n$ occurrences per pair $y,t$ by fixing $x$, so this costs $o(n^3)$ exceptions. All the discarded incidence and flip costs also sum to $o(n^3)$. For the second claim fix $b$ typical for $|J_b|=(r/2+o(1))n$ and use the cut of $G$ in $x$ against $J_b$. The atom bound for $x,b$ permits this test. The same proof applies to $b'$ using (4).

## 4. Forcing a sparse key

In the paired core the matching at $b$ between $I_b$ and $J_b$ is defined and onto up to $o(n)$ exceptions for typical $b$ by the two-paired type bound. Write $c=L_b a$ for that actual matching. By the flip at $b$ from the first cell of (2), and analogously at $b'$,
$$
                a\in R\quad\Longleftrightarrow\quad L_b a\notin S  \tag{5}
$$
up to $o(n)$ exceptions on the matching. At $b'$ this uses $G_{x'}\simeq G_x$. These estimates hold at almost all positions by the two cell marginals.

For the distinct paired classes in (2), both-positive angles within the core at a common $a$ or $c$, using columns $b,b'$, number $o(n)$ at almost every position. To see the required uniformity, observe that all such angles use witnesses other than the prescribed core Pasches, of which there are $o(n^2)$ in the core. Even if the crossed positions use cells outside the core, any angle involving the two core cells and these different paired classes uses one of the $o(n^2)$ excess witness incidences from ambiguity cost §7. Thus by dropping $o(n)$ first columns we have the bound simultaneously for every second column outside its class. Alternatively one can work with the retained core projections throughout.

If $a\in I_b\cap I_{b'}$ is outside $R$, both its matching outputs are in $S$ by (5), and then in both $J$ sets by (4), outside $o(n)$ exceptions by injectivity. This gives both positive crosses at $a$. Hence
$$
                       |(I_b\cap I_{b'})\setminus R|=o(n).         \tag{6}
$$
Conversely take $c\in J_b\cap J_{b'}\cap S$. There are $(r/4+o(1))n$ such choices by (4). Both preimages are outside $R$ by (5). By (6), up to $o(n)$ losses, neither is in the other $I$ set. This gives two **negative** crosses at $c$. Thus, discarding $o(1)$ probability, the ordered key $u=(b,b')$ belongs to a set $\mathcal B$ of size $o(n^2)$. Indeed each such key supports at least $rn/5$ double-negative angles and their total count is $o(n^3)$. Nothing here says the law is uniform on the keys.

## 5. Conditional sampling at one key

Pass to the typical positions in §§3–4. Choose $L_n\to\infty$ so slowly that $L_n|\mathcal B|=o(n^2)$ and discard keys of mass less than $L_n/n^2$. Renormalization costs $o(1)$. Now draw $t_1,t_2$ independently from the law of $t$ conditional on the same $u$. Its largest conditional atom is $O_r(1/L_n)$ by the atom bound on $b,t$. Each marginal is $O_r(1/n)$. Thus the probability of equality is $o(1)$ and the joint atom on any specific pair $t_1,t_2$ is $O_r(1/(nL_n))$, by bounding just the second conditional factor before averaging. Since the total ordered double-positive load over distinct symbol pairs is $O(n^2)$, its expectation on these draws is $o(n)$.

For each draw at $u$ use the matching at $t$ **from columns to rows**, restricted to outputs in $I=I_b\cap I_{b'}$. By (6) it misses $o(n)$ members of $I$ in mean. If a column is a common input to the two restrictions, both crossed rows are available except at cost at most the sum of the two missed amounts by injectivity. Thus the expected number of common inputs is $o(n)$ including repetitions of $t$. But conditional independence gives the sum of the squares of the input probabilities, at least the square of the mean retained size divided by $n$. After averaging this proves
$$
                              \mathbb E |I|=o(n).                  \tag{7}
$$
In particular the two $F$ columns are almost complementary on $A$ in mean, by their near-half degrees. The same holds in the original experiment since the discarded probability is vanishing.

## 6. A partner in the core is unique modulo paired classes

We claim
$$
                      \mathbb E |J_b\triangle J_{b'}|=o(n).       \tag{8}
$$
For typical $b$ the set $A\setminus I_b$ has size $(r/2+o(1))n$. By (7), with probability tending to one the candidate $b'$ hits all but $o(n)$ members. Work in the descended core, discarding columns with excessive incident projection discrepancies and their mates. The paired classes are now single vertices. The same hit condition holds on the complement of the descended $I_b$ in the row part, with that set of size $(r/4+o(1))n$. This follows by passing through the full lift projections, which are constant on the pairs. The descended table has $o(n^2)$ total positive load, so off $o(n)$ first vertices the total load to all others is $o(n)$ per vertex.

In this remaining table at most **two** different descended columns can meet the hit condition for a fixed first column. Indeed each uses $(r/4+o(1))n$ rows of the fixed set, with only $o(n)$ misses. The sets of symbols matched to those rows in any two such columns have intersection $o(n)$ by the positive load bound and injectivity. Three such sets cannot fit into $(r/2+o(1))n$ symbols. Thus at the original scale there is a list of $O(n)$ pairs $b,b'$ carrying all but vanishing probability.

Now if $|J_b\triangle J_{b'}|\ge\xi n$ for fixed $\xi>0$, then for each such pair only $o_\xi(n)$ rows $x$ meet the first condition of (4), uniformly by the cut of $G$. Each $x,b$ determines $t$. Summing over the list proves (8).

For each typical $b$ there is consequently only one possible **paired class** for $b'$ among the comparisons satisfying (7) and (8) at a slowly vanishing tolerance, after excluding atypical descended columns as above. Otherwise two distinct descended columns have both neighbourhoods within $o(n)$ of one another, one by comparison to the complement of the first column and one by comparison to its actual neighbourhood. They give a linear positive load, a contradiction. Denote the class by $\pi(b)$ when it occurs. We only need uniqueness at each first actual $b$, without assuming an involution of the classes.

## 7. Return to the singleton rows

The comparisons cover all but $o(n^2)$ incidences of $F$ on $X_0\times B$, since each such incidence gives (2) except for the negligible two-paired types and the discarded positions. Fix $b$ typical for this assertion, so all but $o(n)$ of its incidences there are covered. At each covered row $x$ we have $F(x',b')=1$, whence $F(x,b')=0$ in measure by the complementation rule at $P_X$ on $B$. Here $(x',b')$ has multiplicity at most one. Replacing $b'$ by either representative of $\pi(b)$ costs $o(n)$ errors at this $b$ by the class diameters. It follows that $F_b$ and that representative have $o(n)$ common rows in $X_0$. Their sizes there are both $((1-r)/2+o(1))n$, using the cut, the two bounded marginals and the class diameters. Together with (7) we have obtained
$$
           \mathbb E\,|\{u\in X:F(u,b)=F(u,b')\}|=o(n).           \tag{9}
$$

The flip at $t$ from both cells of (2) says, for every actual $(u,y,t)$ up to $o(n)$ errors on typical positions,
$$
                     F(x,y)=1-F(u,b),\quad F(x',y)=1-F(u,b').
$$
By (9) and injectivity, the two bits on the left are opposite except on $o(n)$ of the active $y$ in mean. Yet the set
$$
                  V_x=\{y\in Y_0:(x,y,c)\in E
                                        \text{ for some }c\in C\}
$$
has size $(r/2+o(1))n$ for typical $x$ and $F(x,y)=F(x',y)=1$ on it up to $o(n)$ exceptions by the prescribed $001$ Pasches. The cut of $H$ gives
$$
                     |\{y\in V_x:H(y,t)=1\}|=(r/4+o(1))n
$$
at almost every position (2). For each fixed $x$ use $V_x$ as one side of the cut and then sum over $x$, since the initial position law has atoms $O_r(1/n^2)$ on $x,t$. This is a contradiction.

There is thus no sequence of filling costs approaching the earlier bound. Uniform strictness in (1) follows by diagonal selection of a contrary family as in ambiguity cost §7. This does not exclude arbitrary half-density tables at quadratic count. In particular at the endpoint $b_0=1/8$ the branch in which all three parts are paired has no positive singleton region for (2).
