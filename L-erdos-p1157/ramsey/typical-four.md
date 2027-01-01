# Four-block supersaturation in a typical exact Steiner system

[PROOF, provisional, priority independent review] Uses [design entropy](design-entropy.md) with the enumeration theorem cited there and [matching colours §6](matching-colours.md). This is a result for the **uniform labelled** model. The colouring or retained set can depend arbitrarily on the realized design.

## 1. Statement

Fix $r>t\ge2$ and let $n$ run through admissible orders. Write $l=r-t$, $m=n-t+2$ and $M=\binom nt/\binom rt$. In a uniform $S(t,r,n)$, with probability tending to one the following holds simultaneously for all subsets $S$ of its blocks of relative size $\alpha=|S|/M$. There are at least
$$
          \boxed{\quad \left(\frac{l^2\alpha^6}{4(t-2)!}
                                   -o(1)\right)n^{t+1}\quad}      \tag{1}
$$
unordered sets of four distinct blocks in $S$ of the following specific type. Take a common $(t-2)$-set $A$, and seven distinct points $a,b,c,p,z,d,e$ outside it. Use the four triples
$$
                   (a,b,c),\quad (p,b,z),\quad
                   (p,d,c),\quad (a,e,z).                         \tag{2}
$$
Adjoin $A$ to each triple and enlarge each block by $l-1$ further points, all different from the displayed points, from $A$ and from one another across blocks. The union has **exactly** $4(r-t)+t+1$ points. We count only this intersection type. At $\alpha=1$ the count of this type is asymptotic to the displayed main term. In particular every colouring in a fixed palette of $k$ colours has at least
$$
              \left(\frac{l^2}{4(t-2)!\, k^5}-o(1)\right)n^{t+1}
$$
monochromatic four-sets of this type, by convexity. No control of the error relative to a vanishing density is asserted.

For $S(2,3,n)$ the lower bound is $(\alpha^6/4-o(1))n^3$ on seven points. For $S(2,5,n)$ it is $(9\alpha^6/4-o(1))n^3$ on fifteen points. These are typical-host statements at all sufficiently large admissible orders in the probabilistic sense, distinct from guarantees for **every** host.

## 2. Completion sums on actual blocks

Candidates are all $r$-sets. Use the class $\mathcal B$ of nonnegative arrays with total load at most one at each $t$-set, so total mass at most $M$. The array of marginals $w_B=1/\binom{n-t}{l}$ and all actual designs belong to this class. For each array $v$ and core $A$, project it to
$$
         h_A(x,y,z)=\sum_{B\supset A\cup\{x,y,z\}} v_B
$$
on distinct points outside $A$, setting it to zero on repetitions. Every pair sum is at most $l$ by the load condition, since a block through that pair and core has $l$ possible remaining letters.

Let the tensor on four ordered candidates count the descriptions (2) with the stated disjointness. A single pinned block fixes the core and its own three named positions in $O_{r,t}(1)$ ways. For upper bounds drop the other disjointness requirements and sum by the projected arrays of the other slots, which may all differ. With the first slot fixed, sum the second over $p,z$ at fixed $b$ for a cost at most $ml$, and then both crosses for at most $l^2$. With the third slot fixed, sum over $b$ and for each $b$ sum first over $a$, second over $z$ and fourth over $e$, costing at most $ml^3$. Symmetry deals with either remaining pin.

For two pins, the first two slots leave only the choices of $d,e$. The first and third leave $z$ at the second, then $e$ at the fourth. All arm and cross choices reduce to this case by symmetry. The third and fourth leave a common $b$ at the first two slots, with sum at most $l^2$ by the two pair bounds. Each pinned block has only boundedly many roles. With three slots fixed, at least two of the remaining slot's named positions are fixed, and with four pins the tensor itself is bounded. This proves [matching colours (2)](matching-colours.md) including additional pins. It holds also for any bounded mask on the descriptions.

Use [design entropy (1)](design-entropy.md) and matching colours at mass scale $n^t$ with two colours, selected and blank, including the constant linear test. With high probability, simultaneously for every $S$ there is a subweight $0\le v\le w$ with $\sum v_B=(\alpha+o(1))M$ such that the selected count of descriptions differs from the product count with weight $v$ in each position by $o(n^{t+1})$. Replacing $v$ by $w$ for the whole host is justified directly by the one-colour version. The tensor is on **blocks**. Colouring different projections of the same block independently would not justify this step.

## 3. Product lower bound

For a fixed core write
$$
         f_b(a,c)=(m/l)h_A(a,b,c),\quad
         P(a,c)=\mathbb E_b f_b(a,c),\quad \beta_A=\mathbb E_{a,c}P(a,c).
$$
All expectations here use the $m$ points outside $A$, independently and uniformly. Since $v\le w$,
$$
             0\le f_b\le B_0=m/(m-2),\qquad 0\le P\le1 .
$$
The first bound uses $\binom{n-t-1}{l-1}/\binom{n-t}{l}=l/(m-2)$ and the second uses the pair sums. Allowing all coincidences between the four slots, the product count for this core is $l^4 m^3 Q_A$, where
$$
        Q_A=\mathbb E_{b,a,c,p,z}
                    f_b(a,c) f_b(p,z) P(p,c) P(a,z).
$$
For each $b$ the expectation over $a,c,p,z$ is unchanged by swapping $a,p$. Take the geometric mean of the original and swapped integrands and use Cauchy. This gives
$$
 Q_A\ge\mathbb E_b C_4(\sqrt{f_b P})
       \ge\left(\mathbb E_{b,a,c}\sqrt{f_b(a,c)P(a,c)}\right)^4
       \ge\frac{(\mathbb E_{a,c}P(a,c)^{3/2})^4}{B_0^2}
       \ge\beta_A^6/B_0^2.                                       \tag{3}
$$
Here $C_4$ is the product mean on four corners with replacement, at least the fourth power of the mean by two applications of Cauchy. The penultimate bound uses $\sqrt{f_b}\ge f_b/\sqrt{B_0}$. Also $Q_A\le B_0^2$.

Restoring disjointness costs $O_{r,t}(m^2)$ per core. Repeated displayed letters have $O(m^6)$ choices and each product weight is $O(m^{-4})$. With seven different displayed letters dominate by $w$ in each position. The remaining $l-1$ letters of each block then come from independent uniform subsets off that block's own named points and the core. The probability of hitting a forbidden named letter or any other block's additional points is $O_{r,t}(1/m)$. Each fixed displayed tuple has total product weight $O(m^{-4})$, proving the claim. This check also eliminates repeated blocks.

The mean of $\beta_A$ over all cores is $(1-1/m)\sum v_B/M$. Indeed the sum of the ordered projected masses is proportional to $\sum v_B$ by counting the core and three different named points inside each block. For $v=w$ every distinct pair has projected sum $l$, giving $1-1/m$. Jensen in (3) now gives a lower bound of
$$
             \binom n{t-2} l^4 m^3(\alpha^6-o(1))
$$
for the weighted description count. At $\alpha=1$ the upper estimate matches to leading order.

## 4. Multiplicity and scope

The common core is recoverable as the intersection of all four blocks. After deleting it, the two crossing blocks are the unique disjoint pair. Choose an ordering of that pair and an ordering of the other two blocks in four ways. All five shared letters are now forced. Each crossing block has $l$ private points available for its one displayed private letter. All remaining extensions are unordered. This gives exactly $4l^2$ descriptions per unordered set, proving (1).

The argument transfers arbitrary bounded masks fixed before sampling, subject to the list budget of matching colours. It supplies no density bound in an arbitrary deterministic Steiner system without the linear test property. No input asserts that every locally prescribed set of blocks can be extended to a design.
