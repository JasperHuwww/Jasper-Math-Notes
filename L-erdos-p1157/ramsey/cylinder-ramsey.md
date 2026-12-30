# Four-block supersaturation from certificates for the colour of a covered set

[PROOF, provisional hand proof] The structure here is on a pair projection of a colour, in contrast to the mixed grids in [grid Ramsey](grid-ramsey.md) which constrain the underlying design and allow arbitrary colourings. No half-density or vanishing cut assumption is used. The removal input is [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) via [moving glue §4](moving-glue.md). The implication is qualitative.

## 1. A separate table for choosing the two incident blocks

Let $F$ be any zero-one matrix on two parts of size $n$. Suppose a partial Latin table $E\subset X\times Y\times Z$ has projection $F_0\le F$. Put
$$
 C_Z(E,F)=\sum_{z,s\ne t} F(T_zs,t)F(T_zt,s)
$$
over defined entries of $E$. Use any product law, output $s$, fixed masks and conditional atom bounds (6) of moving glue §4, with independent uniform test point $x$. Write $D$ for the event of a non-null label and acceptance by all the masks. Then
$$
 \Pr[D,\ F_0(x,s)=1]\gg 1,\qquad
 \Pr[D,\ F(x,s)=0]=o(1)
 \quad\Longrightarrow\quad C_Z(E,F)\gg n^3.                    \tag{1}
$$
In the removal proof the self-activation used to count diagonal mass uses $F_0$. The off-diagonal upper bound uses $F$ for both crosses, so its error term is precisely twice the second probability displayed here. Nothing requires $F_0=F$.

Now let $\mathcal B$ be any $u$-uniform family, $u\ge3$ fixed, on $n$ points, in which every pair is in at most $\Lambda$ blocks, with fixed $\Lambda$. Let $F(x,s)$ mean that $x\ne s$ and some block contains both. If
$$
                  \Pr[D]\gg1,\qquad \Pr[D,\ F(x,s)=0]=o(1),       \tag{2}
$$
then $\mathcal B$ has $\Omega(n^3)$ distinct sets of four blocks on at most $4u-5$ points.

**Proof.** For each ordered covered pair $(x,s)$ choose one actual block $B(x,s)$ witnessing it and one third point $z$ of this block. In the resulting triples of ordered points each two positions have at most $\Lambda(u-2)$ completions. Split the triples into at most $1+3(\Lambda(u-2)-1)$ partial Latin tables by greedy conflict colouring. Since their projections partition $F$, some table $E$ has positive accepted mass in (1). Leave the full $F$ in the two crossing tests.

A record of $C_Z(E,F)$ has original blocks $B_1=B(x,s), B_2=B(y,t)$ containing $(x,s,z),(y,t,z)$ and crossing blocks $B_3=B(x,t), B_4=B(y,s)$. The number of records in which $B_1,B_2$ share a point besides $z$ is $O(n^2)$. There are at most $n^2$ choices for the first entry. Given it, choose the second shared point in $B_1$, then $B_2$ through it and $z$, then the entry in $B_2$, all in boundedly many ways. In the remaining records $x,s,y,t,z$ are distinct. Neither crossing block can equal either original block. If $B_3=B_4$, choose the first entry, then this common block through $x,s$, then $t$ in it. The second entry is determined by $t,z$, so there are again only $O(n^2)$ records.

For all other records there are four distinct blocks, with union of size at most
$$
                         2u-1+2(u-2)=4u-5 .
$$
Each unordered four-set gives at most $24u^5$ records by choosing roles and indicated points. This proves the assertion. In particular full pair coverage by a single partial Latin table and a choice of disjoint ground parts are both unnecessary.

## 2. Passing from links to blocks

Fix $2\le t<r$, a finite palette and a bound $\Lambda$ on the number of blocks through any $t$-set of an $r$-uniform family. At each root $S$ of size $t-2$, remove the root from the blocks through $S$ of a specified colour. This link has block size $u=r-t+2$ and pair load at most $\Lambda$. Let $F_{S,j}(x,s)$ be the resulting pair indicator for colour $j$. For convenience keep the full ground set of size $n$ and give the points in $S$ zero incidences.

Suppose $\Omega(n^{t-2})$ roots have some colour $j=j(S)$ and certificates as in (2) for $F_{S,j}$ with uniform positive mass, vanishing error, bounded number of coordinates and bounded atom constant. Then one colour gives
$$
      \boxed{\quad\Omega(n^{t+1})\ \text{distinct sets of four blocks on at most }
                            4(r-t)+t+1\ \text{points}.\quad}      \tag{3}
$$
Indeed the lower constant in §1 is uniform, since a sequence of exceptions with vanishing normalized count would contradict (1) after fixing the finite mask shape. Adjoining $S$ adds $t-2$ points. Each resulting four-set has at most $\binom r{t-2}$ possible roots since a root must lie in its intersection. Sum over roots and pigeonhole the colour. This includes $t=2$ with just one empty root. An $o(1)$ error in mean over the indicated roots suffices by discarding a vanishing fraction.

## 3. Row polynomials with an arbitrary fixed finite palette

For a Steiner system $S(t,r,n)$ colour the **blocks**. At a root $S$ the induced colour of $(x,s)$ is the colour of the unique block covering $S\cup\{x,s\}$ when this is a $t$-set. Suppose at $\Omega(n^{t-2})$ roots the following representation holds outside $o(n^2)$ exceptional ordered pairs per root, with the errors allowed in mean.

* Use an injection $\iota$ of the ground set into a finite abelian group $G$ of size at most $Cn$. The group and injection can depend on $S$, but must be common to the tested rows of this root.
* For every row $x$ take a map $P_x:G\to K$ into a finite abelian group of bounded order and an arbitrary decoder $d_x:K\to\{\text{colours}\}$. Assume all $(d+1)$-fold additive differences of $P_x$ vanish for some fixed $d\ge0$. Every row can have different coefficients and a different decoder.
* The induced colour is $d_x(P_x(\iota(s)))$ wherever the representation is required. It suffices to require this on a product of two sets of positive density. More generally the decoder can abstain if it still returns a colour on $\Omega(n^2)$ pairs and has only $o(n^2)$ wrong non-abstaining answers.

Then (3) holds for **any fixed number of colours**. The design has no additional algebraic hypothesis.

**Proof.** Choose $k=d+1$ independent uniform shares $p_1,\ldots,p_k$ in $G$. Output the point $s$ whose image is $\sum_i p_i$, or null if none exists. Given any proper subtuple the sum is uniform. Thus each point has conditional mass $1/|G|\le1/n$ even given $k-1$ of the shares. Put $p_J=\sum_{i\in J}p_i$, including $p_\varnothing=0$. Expanding the vanishing iterated difference at zero gives
$$
             P_x(p_{[k]})=
              \sum_{J\subsetneq[k]}(-1)^{k-|J|+1}P_x(p_J).        \tag{4}
$$
The values on the right, and the decoder if needed, form a bounded finite transcript. Each test of one value sees only $x$ and a proper subtuple. A row restriction can be included in the empty-set mask and a column restriction by thinning the output. If groups $K$ vary, encode their bounded operation tables as part of the row message.

The mass of non-abstaining answers is bounded below because every ordered pair has probability $1/(n|G|)$. Some fixed transcript attaining one colour has positive mass. Its masks satisfy (2) for that colour, since the total error probability, including repeated points and root points, vanishes. Apply §2. For bounded $t$-codegree families the same argument works if a non-abstaining answer is required to certify merely the existence of a covering block in the indicated colour, with vanishing false-positive mass.

For example, identify points with distinct vectors in $\mathbb F_q^{\lceil\log_q n\rceil}$ for fixed prime power $q$. Each row may classify the second point by any bounded number of ordinary polynomials of bounded total degree followed by a row-dependent lookup table. A difference lowers total degree by at least one, in every characteristic. Padded vectors give null outputs. More generally, a bounded-depth adaptive decision tree of such queries can be expanded into a bounded list of all node polynomials.

The general conclusion for arbitrary colourings would require a further idea. An arbitrary dense colour class need not come with a fixed-complexity certificate of the form (2). In particular (4) cannot use an unbounded degree or an unrestricted output alphabet in the pigeonhole step.

## 4. Unbounded value groups and Boolean combinations of identities

The bounded alphabet in §3 can be dropped for a fixed number of **zero tests**. More generally use a fixed finite collection of allowed masks as in [moving glue §4](moving-glue.md). A row may combine any bounded number of tests of the form
$$
             \sum_{J\in\mathcal J} a_{h,J}(x,\mathbf p_J)=0
                                      \quad\text{in }K_{x,h}.      \tag{5}
$$
The groups $K_{x,h}$ can be arbitrary abelian groups. The functions in each summand are unrestricted. Row decoders map the entire Boolean vector to a colour. The base domain, before imposing (5), must have mass bounded below and be given by allowed masks and output thinning. Assume the answer certifies a covering block of this colour there, with vanishing total error. Here it is important to require a colour everywhere in that domain, up to vanishing exceptions. A separate abstention option defined by (5) could discard all the successful nonzero tests. Then (2) holds for a colour along a further subsequence of every subsequence. This suffices for the uniform supersaturation conclusion.

**Proof.** Include the empty-set mask for row restrictions. It preserves the atom condition by averaging. Pass to a subsequence where all joint densities of the finitely many decoder types and truth patterns on the base domain converge. Fix one decoder of positive limiting mass. Among its positive limiting patterns choose an inclusion-maximal set $I$ of tests with **nonzero** sum. On this decoder the total mass where all tests in $I$ are nonzero and any other is nonzero tends to zero. It thus suffices to certify just the nonzero tests in $I$ on a positive subfamily. If $I$ is empty there is nothing to test.

Only finitely many group elements occur in each row at fixed order. For each $(x,h)$ the subgroup they generate admits a random homomorphism $\chi$ to $\mathbb R/\mathbb Z$ such that at every nonzero element $v$ the probability of distance at least $1/4$ from zero is at least $1/3$. Indeed write the finitely generated abelian group as a product of cyclic factors, sending generators independently and uniformly to the corresponding roots of unity or to the whole circle for an infinite factor. The image of $v$ is uniform on the circle or on a nontrivial cyclic subgroup. In a cyclic subgroup of order $b\ge2$ the number of integers in $[b/4,3b/4]$ is at least $b/3$, by rounding or checking residues modulo four.

Choose these maps independently across the tested indices. A proportion at least $3^{-|I|}$ in expectation of the chosen pattern has all the transformed sums at distance at least $1/4$. Fix a choice with at least this mass relative to the pattern. With $M=|\mathcal J|$, round each transformed summand down in the circle representative interval $[0,1)$ to a multiple of $1/(16M)$. The total error in circle distance is at most $1/16$. A rounded sum at distance at least $1/8$ certifies a genuine nonzero, and all the retained robust cases pass this test. By pigeonhole choose one transcript of the rounded summands of positive mass. Each rounded summand can be tested by one of the allowed masks. All answers except a vanishing mass give the chosen colour, by maximality and the original error assumption. This proves the assertion.

In particular §3 works for any fixed Boolean combination of bounded-degree additive polynomial identities, even for vector outputs of unbounded dimension, and over growing fields when the input labeling and share law satisfy the size condition. Equation (4) supplies (5), absorbing the signs into the summands. One may also allow a bounded number of equality comparisons between two completely arbitrary messages on different allowed coordinate sets. For example, on a two-share input a row may compare arbitrary functions of the individual shares for equality, even with no bound on their range. Embed the finitely many values injectively in an abelian group and subtract.

The condition on the **input** group can instead be stated directly as a condition on an independent share law. It suffices that every point of the tested column set is output with probability at least $c/n$ and at most $C/n$ unconditionally, with the upper bound also holding given any proper subtuple used by the tests. This permits an embedding in an ambient group of arbitrarily large order. For instance for the columns $1,\ldots,n$ in the integers and fixed $k$, take $k-1$ independent uniform shares in $[1,n]$ and one independent uniform share in $[-kn,n]$. Each target has probability $1/((k+1)n+1)$, and after fixing a proper subtuple any single remaining free share suffices for the upper bound. The same proof works for a bounded fixed number of integer coordinates on a box of volume comparable to $n$.

## 5. Checks and limits

[Finite checks](check_cylinder_ramsey.py), seed 1157297, include 852 links, 51,240 ordered entries and 112,640 double-cross records. The two discarded cases had sizes 22,886 and 66. The other 89,688 lifted to 24,632 distinct sets within the separate host runs, with all span and root bounds checked. There were 23,608 evaluations of (4), 91,482 one-missing-share fibres, 435 cyclic element tests and 11,600 discretization tests. The examples include a Steiner quadruple system on 16 points, as well as examples with repeated pair coverage. These are checks of finite identities only.

A dense positive certificate is a sufficient condition for the four-block count. No assertion here turns arbitrary high correlation into vanishing classification error. In particular neither an unrestricted decoder on an unbounded group nor a growing number of zero tests is covered. No five-block conclusion follows just by adding an arbitrary pair in the same colour.
