# A second extremal board without a return hypothesis

[PROOF, provisional hand proof] Suppose a full Latin table with two colours satisfies $N=o(n^2)$ and $\mathcal E_f\to4$. Then
$$
     \boxed{\quad\max(\mathcal E_g,\mathcal E_h)\longrightarrow4,
        \qquad \min(\mathcal E_g,\mathcal E_h)\ge2-o(1).\quad}        \tag{1}
$$
There are two ordinary near-Hadamard boards with the exact erased comparison, on the same dense partial Latin quotients for the two colours. The other board can still depend on a bit from each end. We use [one-board quartets §§1–8](one-board-quartets.md), including the matching assertions before quotient deletion. This removes the short-return hypothesis from [two-board reduction §4](two-board-reduction.md). The single-board estimate of [three Gram matrices §9](three-gram.md) is essential in the last step.

## 1. A two-sign test on a partial Latin table

Let $i,j,k$ denote row, column, symbol of an order $m$ partial Latin table missing $o(m^2)$ cells. Let $A$ be a full sign board on $i,j$ of cut discrepancy $o(m^2)$ from zero, also against arbitrary row and column signs. Fix $R$ containing at least half the symbols and put $D$ equal to its complement. For each $l\in D$ take arbitrary functions $P_i^l:\{\pm1\}\to\{\pm1\}$. Suppose
$$
        P_i^l(t A_{ij})=P_{i'}^l(t A_{i'j})\quad(t=\pm1)           \tag{2}
$$
whenever $(i,j,k),(i',j,l)$ are present and $k\in R$, with $o(m^3)$ exceptions in all. Then there are signs $\beta_l$ such that
$$
           \#\{(l,i):P_i^l\text{ is not identically }\beta_l\}
                           =o(m^2).                               \tag{3}
$$

To prove this fix the common board $M$ which is $+1$ on $R$ positions and $-1$ elsewhere. Ignore $o(m)$ letters $l$ with more than $o(m)$ missing positions on their own lists or more than $o(m^2)$ exceptions involving them in (2). The thresholds can be chosen uniformly by Markov. For each remaining $l$ consider the type of row $i$ given by $P_i^l(+)+P_i^l(-)$, with values $2,-2,0$. Equation (2) forces the two types to agree. Each row $i'$ in the $l$ list sees $|R|$ distinct other rows up to a total of $o(m^2)$ missing neighbours or tests. For a type with $b$ rows this costs at least $b(|R|-b)_+$ missing or failed incidences, counting also the missing entries of $l$ at cost $|R|$ per entry. Thus either a single type has all but $o(m)$ rows or two types have $(1/2+o(1))m$ each. In the latter case $|R|=(1/2+o(1))m$.

For each $l$ in the two-type case assign opposite signs $b_i^l$ to those two types, assigning any leftover rows arbitrarily. On the $l$ list put $c_j^l=b_{i'}^l$, extending arbitrarily. Then $b_i^l c_j^l=1$ on almost all positions of $R$, with $o(m^2)$ absolute exceptions. The balance of $b^l$ implies
$$
                        M(i,j)=b_i^l c_j^l                         \tag{4}
$$
up to $o(m^2)$ changes on the full board.

If almost every row has type zero, put $P_i^l(t)=b_i^l t$ on those rows and $c_j^l=b_{i'}^l A_{i'j}$ on their entries of the $l$ list, again with arbitrary extensions. Equation (2) now gives $b_i^l A_{ij}c_j^l=1$ on almost all $R$ positions. Cut discrepancy shows that this predictor is positive on $(1/2+o(1))m^2$ positions. Thus in this case
$$
                      M(i,j)=b_i^l A_{ij}c_j^l                     \tag{5}
$$
up to $o(m^2)$ changes. In both cases the corresponding predictor is positive on its **own** $l$ list except for $o(m)$ errors, where $M$ is negative.

Treat (4) and (5) separately. Within each family fix a reference predictor if the family is nonempty. Every predictor there agrees with the reference outside $o(m^2)$ positions, uniformly in $l$. After cancelling the common factor (one or $A$), the normalized inner product factors as the product of those of the two sign vectors. Hence both vectors agree with their reference factors up to simultaneous negation and $o(m)$ exceptional coordinates. Each $l$ list uses any coordinate at most once. The reference is therefore positive on $m-o(m)$ positions of **each** list in that family. The lists are disjoint, while the reference disagrees with $M$ at $o(m^2)$ positions. Thus both families have size $o(m)$. The only remaining types are almost constant of sign $+$ or $-$, giving (3).

## 2. Application to the physical readings

Write the lift as in [two-board reduction (1)](two-board-reduction.md). Choose $R$ to be the symbols with $B$ independent of $q$ and $D$ the others, interchanging $X,Y$ and their bit conventions if necessary so $|R|\ge m/2$. Every $l\in D$ has $C_{jl}$ independent of $p$. Use the positive quotient. The board $A$ has the required discrepancy since $\|AA^\top-mI\|_*=o(m^2)$ implies $\|A\|_{\rm op}=o(m)$.

Set
$$
                       P_i^l(r)=B_{il}(r,+)B_{il}(r,-).
$$
For the two entries in §1 take a common physical $y=(j,s,v)$. The row bits are $r=s A_{ij},r'=s A_{i'j}$ and $q_l=v C_{jl}(s)$. The opposite crosses on $g$ give
$$
       B_{ik}(r) B_{i'k}(r') B_{il}(r,q_l) B_{i'l}(r',q_l)=-1.
$$
This holds for both choices of $v$ and $s$ except on $o(m^3)$ comparisons. Indeed the missing law on a crossed rectangle costs at most $m$ comparisons per failed rectangle by fixing the column or one of its possible values. The physical examples above each retained matched end are all present. Multiply over $v$ to obtain (2). Now (3) allows absorbing the $q$ dependence into $p$ on $D$ outside $o(m^2)$ rectangles, since $C$ there does not read $p$. We are left with
$$
                         g=up B_{ik}(r)                           \tag{6}
$$
up to $o(n^2)$ entries. This part of the proof uses neither cycles nor any assumption of completability.

## 3. From columns to rows at the same energy

In (6) the four columns at a symbol quartet are identical up to sign and the negligible errors. Their contribution to $\|g^\top g\|_F^2$ is at least $(4-o(1))n^3$. Thus $\mathcal E_g\to4$ by (11) of the three-Gram note. To see the required row assertion on the **original** quartets, consider $gg^\top-ff^\top$. Its entries outside common retained row quartets have total absolute value $o(n^2)$ by (3) of that note. Indeed all but $o(n^2)$ two-opposite comparisons on the $Z$ and $Y$ matchings stay in those quartets and true hits cost $o(n^2)$. The entries are bounded by $2n$. The corresponding squared sum of $ff^\top$ is $o(n^3)$ by the first board's saturation. Thus the squared sum of $gg^\top$ off the quartets is $o(n^3)$ as well.

The within-quartet positions number $(4+o(1))n$, so their normalized absolute inner products must average $1-o(1)$. In particular, up to $o(m^2)$ changes the product $B_{ik}(+)B_{ik}(-)$ depends only on $i$, as is seen by comparing the two $u=+1$ rows. Change $u$ depending on $i,r$ to obtain an ordinary board $B_{ik}$. This does not affect $f,h$. The near-Hadamard trace estimate follows as in [energy quartets §5](energy-quartets.md). The $h$ board has two nearly opposite rows at every fixed $j,s$ outside the negligible exceptions. These pairs and the diagonal give $\mathcal E_h\ge2-o(1)$. This proves (1).

After removing cells affected by the new errors, the same formulas apply to either sign. Now $f=rsA_{ij}$ and $g=upB_{ik}$ are ordinary, while $h=vq C_{jk}(s,p)$ is allowed. At two cells through $j$ the erased comparison for $B$ follows exactly as for $A$ by interchanging $Y,Z$. The four-sign comparison also holds when both crosses are occupied. The remaining variable board cannot in general be replaced by an ordinary one in the finite problem, by [two-board reduction §5](two-board-reduction.md).

## 4. Even closed cycles in all three families

After the deletions of §3, **every** closed relative cycle of two different lists has even length, where length counts moves on one part. For example take two symbol lists $k,l$. Along two edges $(i,j,k),(i',j,l)$ of a closed cycle both crossed $XZ$ positions are covered by the same cycle. Therefore $B_{ik} B_{il}$ changes sign from $i$ to $i'$ by the odd test on $B$. The same argument applies to two column lists with $A$, and to two row lists with either of the boards on a pair involving $X$. This reasoning is exact for each retained quotient. It does not bound the number of open paths.

## 5. A finite form of the two-sign test

In §1 write $\epsilon$ for the missing fraction and $e$ for the number of failed comparisons divided by $m^3$, counting a failure of either sign once. Write $\Delta=m^{-2}\max_{b,c}|\sum b_i A_{ij}c_j|$ over sign vectors. Without any oddness condition, the fraction in (3), normalized by $m^2$ and minimized over $\beta$, is at most
$$
                      512\big(\sqrt{2\epsilon+e}+\Delta\big).      \tag{7}
$$
This is a nonoptimized absolute constant.

Let $\lambda\ge\sqrt{2\epsilon+e}$ be positive. Assume $\lambda+\Delta<1/512$ since the other case is immediate at the indicated cutoff. For each $l$ charge its missing list fraction, plus $\epsilon$ and its failed comparison count divided by $m^2$. The sum divided by $m$ is at most $2\epsilon+e$, so at most $\lambda m$ symbols cost more than $\lambda$. At a remaining symbol every type fraction $p$ satisfies $p(1/2-p)\le\lambda$ by the degree proof. If $p\le1/4$ this gives $p\le4\lambda$, and otherwise $p\ge1/2-4\lambda$. There are one or two large types. When just one sign-constant type is large we pay at most $8\lambda$ in row fraction.

In the two predictor cases (4),(5), failure to predict positive on $R$ positions costs at most $17\lambda m^2$, accounting for missing $l$ and failed equations once and for at most $8\lambda m$ exceptional rows on either side. The predictor is positive on at most $(1/2+4\lambda+\Delta/2)m^2$ positions, by balance in (4) and discrepancy in (5). Since $M$ is positive on at least $(1/2-\epsilon)m^2$ positions, its distance to the predictor as a fraction is at most $\eta=38\lambda+\epsilon+\Delta/2$. We choose the column factor in both cases so that the predictor is positive at **every** present $l$ entry, including at the arbitrary row extensions.

Two predictors of one kind have distance at most $2\eta$. The absolute inner products of their corresponding factors, divided by $m$, are both at least $1-4\eta$ and their signs agree. Thus up to simultaneous negation each factor differs from the reference on at most $2\eta m$ positions. On every such $l$ list the reference differs from $M$ at least $(1-\lambda-4\eta)m>m/2$ times. Hence at most $2\eta m$ symbols of this kind occur. This proves the upper bound $\lambda+8\lambda+4\eta$ and therefore (7) by lowering $\lambda$ to the cutoff.

The square root in the error term is necessary for this abstract implication. In the complete binary addition table of order $m$ take half the symbols for $R$ according to a nonzero binary functional, initially the zero class. Swap $s$ symbols out and $s$ in, $1\le s\le m/2$. For the $s$ removed symbols $l$ let $P_i^l$ be constant in its argument with sign given by the functional on $i$. For the other $D$ symbols take all signs positive. For a removed $l$ the equation fails exactly when the other symbol was swapped in. Thus $e=(s/m)^2$, while the minimum changed fraction is $s/(2m)$. The board $A$ is unused and can be Walsh, with $\Delta\le m^{-1/2}$. Choose $\sqrt m\ll s\ll m$. This is an example for §1 and gives no Latin colouring close to the energy thresholds by itself.
