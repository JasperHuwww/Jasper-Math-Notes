# Arbitrary products with homogeneous fillings on punctured field lines

[CANDIDATE PROOF, conditional on the new sparse-defect argument and the four-position theorem] The two earlier inputs are [sparse defects §§1–4](sparse-defects.md) for a finite test, and [pinned transfer §§1–4](pinned-transfer.md) for fixed finite laws. The corresponding external inputs are indicated there. The line classification, test and change-of-law construction here are local deductions for independent audit.

## 1. Statement

Fix a bound on the powers of two $q$ allowed below. Take $V=\mathbb F_q^d$, $P=V\setminus\{0\}$, $b=q^d-1$, $a=q-1$. A line always means a one-dimensional **linear** subspace with zero removed. Let $\phi:\mathbb F_q^*\to\mathbb F_q^*$ have both $\phi(t)$ and $\phi(t)/t$ permutations as functions of $t$. Use the following Latin table on $P$,
$$
 L(x,y)=\begin{cases}
           x+y & x,y\text{ independent over }\mathbb F_q,\\
           \phi(t)x & y=t x .
         \end{cases}                                             \tag{1}
$$
In a fixed row the internal cells cover its line once and the other cells cover its complement once. The column property uses the second permutation. The table commutes with the full linear group over $\mathbb F_q$. Permuting the three parts gives the same kind of table, since external triples have sum zero and the internal relation stays homogeneous and Latin.

For any product of such tables of total order $N$, with no bound on the dimensions, number or repetitions, any set of at least $\delta N^2$ cells has at least $c(\delta,q_{\max})N^3$ ordered matched rectangles
$$
                 (x,y),\ (u,y),\ (x,v),\ (u,v),
                      \qquad L(u,y)=L(x,v) .                    \tag{2}
$$
The orientations may even be specified per coordinate. The trivial rectangles are included. Any further bounded-order Latin factors may be adjoined, with dependence on their order bound. For products of Steiner systems this implies $\Omega(N^3)$ distinct four-block sets on at most seven points in any fixed positive-density subset of unordered blocks, and hence for any fixed palette. For example take $\phi$ from any Steiner system on $\mathbb F_q^*$ invariant under multiplication, including its diagonal operation. Apply [pinned transfer §4](pinned-transfer.md) or the fixed tripartition argument in sparse defects §2 to pass to unordered blocks.

At $q=2$ this includes the ordinary binary projective family. For $q>2$ the filling is the same in all scalar charts of the factor. We make no arbitrary-length assertion here for independent arbitrary fillings of different lines.

## 2. Types in a large factor

Classify a rectangle by the rank of $x,u,y$ over $\mathbb F_q$, which is also the rank of all four inputs. In a Latin equation the fourth input is determined, and it lies in the span since (1) restricts to each punctured subspace. Call a cell internal when its column is $t$ times its row, and call $t$ its ratio. All other cells are external. In the following use mass units
$$
                   w=\frac{b(b-a)}{b^3}=\frac{b-a}{b^2}.
$$
Each ordered independent pair has $b(b-a)$ possibilities in total, so one orbit determined freely by such a pair has mass one in these units.

* Rank one has actual probability $a^2/b^2$. Choose a uniform line and a uniform matched rectangle of its table of order $a$.
* Rank three has all cells external and is one orbit. Its mass in units is $H=b-(q^2-1)$. Choose $x,y$ independent in the linear sense, then $u$ outside their span. Here $v=x+y+u$.
* Rank two with any internal cell has exactly $4a-1$ orbits, each of mass one. For each ratio one can prescribe either middle alone to be internal. For each $t\ne1$ one can prescribe either outer alone to be internal. The two outer cells at ratio one are always paired in this rank.
* All remaining rank-two rectangles have every cell external. There are $a(q-2)$ nontrivial orbits and one trivial orbit. Each has mass one. The trivial orbit consists of the common external cell at all slots.

Here are checks on this classification. If any cell is internal in rank two, then $x,u$ must be independent. Indeed if they are proportional and either column is on their line, the equation forces the other column onto that line too. With $x,u$ independent the possibilities in order of a prescribed internal slot are
$$
\begin{array}{c|cc}
     & y&v\\\hline
 (x,y)&t x&u+(1+t)x\\
 (u,y)&t u&x+\phi(t)u\\
 (x,v)&u+\phi(t)x&t x\\
 (u,v)&x+(1+t)u&t u .
\end{array}                                                       \tag{3}
$$
Direct substitution gives precisely the coincidences stated, including the duplicate at $t=1$ in the first and fourth rows. For an all-external rank-two orbit take $(x,y)$ as an ordered basis of its plane. Then $u$ and $v=x+y+u$ have fixed coefficients in this basis. Each of the four cells is an ordered basis. Given a plane and a reference basis, write $g$ for a uniform member of $\mathrm{GL}_2(q)$. The four cells, in basis coordinates, have law
$$
                     (g h_1,g h_2,g h_3,g h_4),                  \tag{4}
$$
with fixed invertible matrices $h_i$ determined by the orbit, $h_1=1$. The trivial orbit uses four identities. Finally rank-two mass in units is
$$
           (b^2-a^2)/(b-a)-H=q^2+q-2 .
$$
Subtract $4a-1$ and the one trivial orbit to get $a(q-2)$. This calculation assumes $d\ge3$, which is enough in the large factors. The rank-two classification also works at $d=2$ with $H=0$.

## 3. A finite test for each positive density

There are finitely many allowed pairs $(q,\phi)$, including changes of orientation. For each such type take a test block with growing dimension $d_0$, punctured order $b_0=q^{d_0}-1$ and length $L=b_0$. All its coordinates use that type. Concatenate the blocks, one per type. Require each test cell to have **exactly one** internal position of each ratio in every block. Other positions are external.

Within one block the probability of this event on the punctured square is
$$
            (L)_a b_0^{-a}(1-a/b_0)^{L-a}\longrightarrow e^{-a}.
$$
Its density relative to the ambient full binary square has a further factor $(b_0/(b_0+1))^{2L}\to e^{-2}$. The finite product over types has a positive limit. At every site all projected defects are internal, with at most $a$ incident to a given letter on any axis. Thus the sum in sparse defects (5) is bounded by the sum of $a$ over the types and the maximum tends to zero. Consequently any fixed positive proportion of the test cells gives a positive normalized number of matched rectangles on this product. The probability a uniform matched rectangle anywhere in this product has at least one rank-one coordinate is at most $\sum_{\rm types} L a^2/b_0^2=o(1)$.

Fix a single sufficiently large finite test in which every subset of relative density at least $\delta/2$ admits a matched rectangle with no rank-one coordinate. By (3), in each block of any such rectangle **every one** of the $4a-1$ internal rank-two orbits occurs exactly once. Write $h$ for the number of rank-three sites and $m_e$ for the number in each all-external nontrivial rank-two orbit $e$. These are integers between zero and $L$. They need not be the same across rectangles. The test allows arbitrary trivial external sites.

## 4. A common map of all test cells

Take a cutoff so large in terms of the chosen finite test that all the following choices and comparisons apply for $b$ above it. For each such target factor use the source block of its type and draw one of the following independent map choices. Each choice is used on **all** test cells at once.

1. With probability $a^2/b^2$ output a common internally uniform cell, meaning a uniform line and a uniform ordered cell within it.
2. With probability $Lw$ select a uniform test site in this block and a uniform injective $\mathbb F_q$-linear embedding of its vector space into the target. Map both inputs of that site by the embedding.
3. Otherwise output a common uniform external cell.

On smaller factors and additional bounded factors use a common uniform cell. All choices are independent across factors. For a fixed test cell the mass on each ratio $t$ in a large target is
$$
                   a/b^2+w=1/b .
$$
The images are uniform within their cell classes by the target linear group. Thus each test cell has uniform product image. Given a set of density $\delta$, with probability at least $\delta/2$ the preimage has relative density at least $\delta/2$. By §3 and the finiteness of the test, some fixed successful test rectangle has four-hit probability bounded below by a positive constant depending on the test and $\delta$.

In each large target its image law is uniform inside each orbit used in §2. Rank one has been replaced by an internally uniform common cell at the same total probability. Each internal rank-two orbit has exactly its original unit mass. The rank-three mass in units is now $h$, the nontrivial all-external rank-two masses are $m_e$, and the balance is on the trivial external orbit. Indeed injection preserves every linear relation, and the extension of independent lists to bases makes the image uniform on its orbit. Type (1) is preserved without choosing bases separately on the individual lines.

## 5. Comparison to the actual law

We show that this image law for the **fixed rectangle** can be reached from the product of true matched laws in a bounded number of comparison rounds. Each round preserves the implication from positive success after the round to positive success before it, uniformly in the number of factors, even with arbitrary different sets in the four positions.

For a round choose the sublaw to be modified at each factor by independent flags and condition on the flags, any selected charts, and every unmodified output. Four unrelated tests remain on the selected sites. A lower bound $\eta$ on average after modification gives conditional success at least $\eta/2$ on outside mass at least $\eta/2$. A uniform conditional comparison at this density gives the desired implication. All selections below have the same probabilities and chart distributions before and after the round.

**Common cells.** Replace rank one by the internally uniform common cell, conditioning on its line. Similarly replace the entire matched law of every bounded factor by its uniform common cell. Indeed success afterwards is the density of the intersection of the four tests on the common cell product. Beforehand apply the bounded Latin product assertion of [pinned transfer §4](pinned-transfer.md) to that intersection. Every order here is bounded in terms of the test.

**Rank three.** Put $k=q^{d-2}$. Choose a uniformly linearly relabelled additive subsquare on two cosets $A,C$ of a codimension-two $\mathbb F_q$-subspace $U$, independent in the quotient. Use the same cosets for the rows and columns throughout that subsquare. Every cell is external, using ordinary addition, and a uniform step in the additive group of $U$ is trivial with probability $1/k$. Every nonzero step yields rank three, since two representatives of the independent cosets together with a nonzero vector in $U$ are independent. Uniform relabelling makes each of the two outcomes uniform within its orbit.

If the current rank-three and trivial external masses in units are $H_0,T_0$, reduce the former by $l$ and raise the latter by $l$ whenever
$$
                 0\le l\le\min(H_0,(k-1)T_0).
$$
Select the subsquare mixture with mass $lk/(k-1)$ in units and replace its step by zero. The comparison follows from the abelian product argument of [product steps §2](product-steps.md) on the selected coordinates. Initially $T_0=1$, $H_0=H$. Aim for $H_0=h$ by taking the largest permitted reduction up to this goal. Before the final round $T_0$ multiplies by $k$ at each round. For large targets $H\ge L$ and $k^2\ge 1+H$, so two rounds suffice. Now $T_0=1+H-h$ is greater than $L+1$ by enlarging the cutoff.

**All-external rank two.** For each orbit $e$ in turn, use just its one unit of mass and the trivial external mass. Work in a uniform plane with the representation (4). If $m_e=1$ no change is needed.

* If $m_e=0$, select one unit of each of the two orbits and change their equal mixture to the common basis. After the change success on these selected sites is the density of a common intersection. Beforehand the mixture has uniform marginals on $\mathrm{GL}_2(q)$ and contains every diagonal point with positive mass. Apply the four-slot same-set theorem of [pinned transfer §§1–3](pinned-transfer.md) to the intersection.
* If $m_e=m>1$, select one unit of orbit $e$ and $m-1$ trivial units, and change the mixture to pure $e$. In each slot relabel its observed basis by right multiplication by $h_i^{-1}$. After the change all four relabelled observations are the same uniform $g$. **Before** the change they have law
$$
       \frac1m (g,g,g,g)
         +\left(1-\frac1m\right)(g h_1^{-1},g h_2^{-1},g h_3^{-1},g h_4^{-1})
$$
in mixture notation. Again the four-position theorem applies to the intersection after this relabelling. The two directions of change do not require a symmetric distribution of the four ordered starts.

In both cases the sum of all requested increases is at most $L$, so the available trivial mass suffices. For each fixed finite source test there are only finitely many laws here, including the values of $m$. Split rounds by law or take the finite product of the laws and read the appropriate coordinate at each site. This gives bounds independent of all target orders and multiplicities.

The remaining mass is necessarily the required trivial external mass. Thus all the rounds together implement the image law in §4. Reading the comparisons backwards proves the claim of §1.

## 6. Scope

This changes the zeroing of a diagonal in the original binary projective problem to a simultaneous finite list of all scalar ratios. The reason arbitrary fillings are harder is visible in (3). The required output at an internal middle is prescribed by $\phi(t)$, and the embedding in §4 must preserve it on every line hit by the test. A choice of unrelated fillings on each target line need not have this equivariance. The proof also gives no uniform control as $q$ grows, and the finite constants depend on the analytic and combinatorial inputs. No conclusion for the general BES problem follows.

## 7. A nonprojective example

Over $\mathbb F_8$ take
$$
                      \phi(1)=1,\qquad \phi(t)=t/(1+t)\quad(t\ne1).
$$
On every punctured line this is the binary projective operation conjugated by inversion in scalar coordinates. Thus (1) is a Steiner quasigroup. Every internal pair fails the ordinary binary addition rule, since $t^2+t+1=0$ would require a nonidentity element of order three in a group of order seven. For $d\ge2$ the resulting system is not isomorphic to the binary projective one. Adjoin a zero as identity and change all diagonal products to zero. This construction is intrinsic to the Steiner system, and it gives an associative operation in the projective case. In the example take distinct $x,y$ on a common line and $z$ outside it. Then $(x*y)*z=L(x,y)+z$ and $x*(y*z)=x+y+z$ are different. This argument also works with inversion over any $q\ge8$ by choosing a suitable ratio.

The defect fraction for the ordered table at $q=8$ is $7/b$, compared to $1/b$ for the projective table. In particular with length $b$ the proportion of cells where the product outputs differ in the natural labelling tends to $1-e^{-6}$. The finite transfer includes even lengths arbitrarily larger than $b$. See [exact seven](defect-seven.md) for a distinction in the limiting extremal problem.
