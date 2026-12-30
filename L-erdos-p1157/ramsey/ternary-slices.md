# No missing permutation in a ternary slice on almost every binary line

[Local proof modulo multidimensional density Hales–Jewett, provisional]

## 1. Statement

In [ternary changes §1](ternary-changes.md) keep the same hypotheses. For all but an $o(1)$ fraction of the binary lines the following holds for every ordering of the three variables $X,Y,Z$, every letter $a$ and every ternary permutation $\sigma$:
$$
                 \Pr(X=a,\ Y=\sigma(Z))\ \ge\ 2^{-40}.                \tag{1}
$$
This strengthens the obstruction to disjoint supports. For example, two uniform outside letters that remain individually uniform given a specific nonempty middle requirement already suffice for a hit, even if they are coupled. The conclusion does not state that all cells have positive mass.

## 2. Two binary set facts

Use normalized counting measure in each group being discussed.

**Small sumset.** In a finite binary vector space, two sets $X,Y$ of density at least $.32$ cannot have $X+Y$ of density at most $.34$. Indeed if $d\in X+X$, two translates of $Y$ inside the sumset give $|Y\cap(Y+d)|\ge .30N$, where $N$ is the order. Thus $X+X\subseteq Y+Y$, and conversely. This common set $K$ is closed under addition since any two such intersections meet inside $Y$ of size at most $.34N$. Also
$$
          .32\le |K|/N\le .34^2/.30<.5
$$
by summing the intersections. No binary subgroup has such density.

**Large sum-free set.** If $R$ has density greater than $5/16$ in a finite binary space and $(R+R)\cap R=\varnothing$, then $R$ lies in a coset of an index-two subgroup opposite zero. Here is a proof to specify the only input needed. If no odd number of members sums to zero, sending each member to $1$ defines a linear functional on their span, which extends. Otherwise take a shortest odd zero sum of length $l\ge5$. Its members are distinct and every proper subset is independent, since a shorter even dependency would leave a shorter odd one.

For $l\ge7$ take the cycle of partial sums with successive differences in $R$. In every translate at most two of its vertices lie in $R$. Otherwise any two such vertices are also joined by a walk of length two through zero in the graph with differences in $R$. The odd arc between them has length at least $l-2$ by minimality, so the even arc has length two. Three distinct vertices cannot be pairwise separated by two steps on an odd cycle of length at least seven. Averaging over translates gives density at most $2/l$, impossible.

For $l=5$ identify their span with the four-bit cube, with the five differences the unit vectors and the all-ones vector. In each coset, $R$ avoids differences of weights one and four. Translate a nonempty intersection to contain zero. All other words have weights two and three. The two-subsets are pairwise intersecting, so at most three occur. Every three-subset must omit a point common to all the two-subsets, since containment would give distance one. With $0,1,2,3$ two-subsets the respective upper bounds on three-subsets are $4,2,1,1$. This gives at most five points per coset, again impossible. This proof asserts no novelty for the set fact.

## 3. The balanced-slice obstruction

Let $H$ be a finite binary vector space. Let $A$ have density at least $.33$, and let $g,h:H\to\mathbb F_3$ each have every letter frequency within $1/300$ of $1/3$. We claim that there are $x\in A,y\in H$ with
$$
                                g(y)=h(x+y).                            \tag{2}
$$

Assume avoidance. For $d=x+x'$ with $x,x'\in A$, if $g(y)\ne g(y+d)$ then both $h(x+y)$ and $h(x+y+d)$ must equal the same remaining letter. Thus the change fractions of $g,h$ at $d$ sum to at most one. For every other $d$ their sum is at most two. The mean sum over $d$ is at least $4/3-6/300^2$, by the two frequency hypotheses. Therefore
$$
                        R=H\setminus(A+A)
                    \quad\text{has density greater than } .33.
$$
This $R$ is sum-free. If $d,e,d+e\in R$, the four translates of $A$ by $0,d,e,d+e$ are disjoint, contradicting its size. By §2, $R$ lies in the opposite half of some index-two splitting.

Then $A$ lies in a single half. Indeed if it meets both halves, their two pieces, measured in the subgroup, have densities summing to at least $.66$, and their sumset has density at most $1-2(.33)=.34$ in the opposite half because it avoids $R$. Both pieces would have densities at most $.34$ and hence at least $.32$, impossible by the first fact in §2 after translating into the subgroup.

Translate $A$ to the subgroup, translating $h$ correspondingly. In either half compare the two sets of any one letter of $g$ and $h$. If both are nonempty, their sumset must avoid $A$, which has relative density at least $.66$. Thus each letter set in that half has relative density at most $.34$. In the other half both letter sets must have relative density at least $.66-.34=.32$, and their sumset also avoids $A$. This is impossible by §2. Hence for each letter its two sets occupy disjoint halves. Each letter occurs in both functions, so for $g$ alone each letter occupies exactly one half. Two letters must use the same half and each has relative density at least $.66$ there, impossible. This proves (2).

## 4. Transfer

As in [ternary changes §3](ternary-changes.md), a positive-density exceptional family would give a single failed test on an entire common affine grid with $N=2^{18}$ elements per axis, by multidimensional density Hales–Jewett on the alphabet of four pairs of bits. Realize the three slices simultaneously, incorporating the permutation in the third. The expected sum of nine squared deviations from $1/3$ is $2/N$. Failure of the tolerance $1/300$ has probability at most $120000/N$ by the same zero-sum calculation as there. The probability of any instance of (2) for the first slice's prescribed letter is at most $N^2 2^{-40}=1/16$. Their sum is below one. This contradicts §3. Since only finitely many tests are involved, (1) holds simultaneously with both bounds of ternary changes.

## 5. Consequence for one nonempty middle set

On a good line fix a middle letter. The three-by-three array of centre masses on this slice has no permutation of zeros by (1). Hence any two required outside letters whose joint law has both uniform marginals have expected centre mass at least $2^{-40}/3$ in this slice. Indeed a doubly stochastic matrix is a convex combination of permutation matrices. In this size one can also find a matching of positive entries by the row and column sums, subtract its minimum weight and iterate. This works conditional on any particular nonempty middle set as long as both outside requirements still have uniform individual marginals under that conditioning, and the centre draw is independent.

