# Gluing along one endpoint alone

[PROOF, provisional hand proof] This replaces the need for two
orientations in [paired endpoint witnesses](paired-endpoint-witness.md)
and [half endpoint witnesses](half-endpoint-witness.md).
In particular the orbit assumption at the other endpoint may
be dropped.

## 1. Statement

Take a full abelian group base $r=j-s$ on parts $P,U,V$. Use
full prescribed Latin fillings and randomize only $V$, with
uniform ordered pairs of distinct images and independence on any
eight different boxes. Assume just the pair partition condition
at $U$ in [endpoint rigidity §1](endpoint-rigidity.md), for the
prescribed pivot $P$ with a lower fraction $\tau>0$. There is
no condition on pairs in $P$. As $m,h\to\infty$ at arbitrary
relative rates, there are constants $\epsilon_\tau,c_\tau>0$
such that with high probability every subtable of density at
least $1/2-\epsilon_\tau$ has at least $c_\tau n^3$ unordered
four-sets spanning exactly seven physical letters **at $P$**.
Here $n=mh$. Each such set consists of two arms at one physical
$P$ letter and the two actual completions at their crosses.
In particular the result applies to a largest colour in every
two-colouring.

An example is any group operation in each box with a common
coordinate at $U_j$ for fixed $j$, using a single group there
and freely varying coordinate bijections at the other two parts
from box to box. With $v=pu$ in those coordinates the relative
moves preserve $u_1^{-1}u_2$, a partition into classes of size
$h$. This example allows noncommutative filling groups. The
base group here is abelian.

We give the new argument for excluding vanishing two-colour
counts at this single pivot. [Half endpoint witnesses §§2–4](half-endpoint-witness.md)
then gives the mark version directly. All statements about
vanishing probabilities below mean along deterministic sequences
of the good events. The exclusion of repetitions, the exact
seven-vertex conclusion and uniform choice of constants are as
in [paired endpoint witnesses §1](paired-endpoint-witness.md).

## 2. A square with a common pivot sign

Suppose that the ordered monochromatic probability at $P$ tends
to zero. By [endpoint rigidity (2)–(3)](endpoint-rigidity.md)
the sign on $U_j\times V_s$ agrees up to vanishing global error
with $b_{j,s}(u)c_{j,s}(v)$, and the product on a uniform
matched square is negative with probability $1-o(1)$. Every
slot has uniform physical pair marginal, so this still holds
after the substitutions.

Index a base square by independent uniform $j,s,d$. Its
matched boxes, indexed by endpoint names, are $(j,s)$ and
$(l,t)=(j+d,s+d)$, with common pivot $r=j-s$. Write
$$
      B_{j;s,t}=b_{j,s}b_{j,t},\qquad C_{s;j,l}=c_{j,s}c_{l,s}.
$$
The product on this square is the product of two signs
$$
       B_{j;s,t}(u) C_{s;j,l}(v),
       \qquad B_{l;s,t}(u') C_{t;j,l}(v').
$$
Conditionally on the physical pivot $p$ these are independent.
Consequently on all but $o(1)$ of the base squares there is a
function $a(p)$ with
$$
 \begin{split}
       a(p)B_{j;s,t}(u) C_{s;j,l}(v)&=1,\\
      -a(p)B_{l;s,t}(u') C_{t;j,l}(v')&=1
 \end{split}                                                     \tag{1}
$$
each up to $o(1)$ error in its own matched box, uniformly on
the retained squares. Indeed take the sign of the first conditional
mean, with arbitrary ties. The error on the first sign is at
most the conditional probability of a positive product and the
error on the other is at most twice that. Average and use Markov.
Call these squares good.

In (1) absorb each random permutation into its $C$ reading.
By the dichotomy of [Latin sign lists §2](latin-sign-lists.md)
with the constant triple, all five functions are near constants
or all are balanced (absolute means $o(1)$). The shared $a$
is essential. We show that only $o(1)$ of the squares can be
of balanced type.

## 3. Deterministic lists and propagation

Before exposure use the lists of [Latin sign lists §1](latin-sign-lists.md)
in each old filling with $\delta=10^{-12}$. Work with signs up
to constant flips, with distance the minimum Hamming fraction
after a flip. In each coordinate two different list members
have distance at least $(1-8\delta)/2$. The actual signs at
each of the two boxes of a good square are within $8\delta$ of
a single list member per box, in all three readings. Given
one list member for the first box, there is **at most one**
possible member at the second, by comparing their $P$ readings
at distance at most $16\delta$. This uses the original physical
$P$ coordinates, which are unshuffled. It also works in reverse.

At fixed $s,t$ consider successive squares starting at $j$ and
$j+d$, both with step $d$. The second box of the first square
and the first box of the next have the same $U$ reading
$B_{j+d;s,t}$. Hence the first list choice determines those
for both entire squares, by the same separation. Likewise any
step along a string or back along it gives at most one continuation.
All propagation in this paragraph uses only unshuffled coordinates.
At each test retain only candidate lists whose $V$ readings have
absolute mean at most $1/100$ for the balanced boxes. If one
good square is balanced, any other good square sharing a $B$
or $C$ reading is balanced too.

Two boxes of the same output name carrying the same $C$ must
have listed $V$ functions agreeing up to sign and Hamming error
at most $16\delta$ **after** applying the actual output
permutations. We use absolute correlation at least $9/10$ as
a necessary test. For a fixed old list in one box and any fixed
physical sign in the other, both of absolute mean at most $1/100$,
a fresh independent permutation in the first gives probability
at most $2/(h-1)$ of passing. This follows from the mean and
variance calculation in [paired endpoint witnesses §4](paired-endpoint-witness.md).
In particular, for a forest of comparisons between different
boxes, with fixed candidate lists (possibly different readings
at the same box for different edges), the probability of passing
all tests is at most $(2/(h-1))^{\#\text{edges}}$ if the box
permutations are jointly independent. Expose a root and then
each child. Each edge has one fresh permutation.

## 4. Two paths of length two

For $d\ne0$, $2d\ne0$ take $j_i=j+id$ for $i=0,1,2$.
Use the following six squares, denoted by their starting
$U,V$ names and their step. Each line consists of two squares
indexed by $i=0,1$.
$$
\begin{array}{c|c|c|c}
       &\text{start}&\text{step}&\text{output pair}\\\hline
  A_i &(j_i,s)&d &(s,t)\\
  D_i &(j_{i+1},s)&-d &(s,s-d)\\
  E_i &(j_i,t)&d &(t,t+d)
\end{array}                                                       \tag{2}
$$
Without restriction on $d$ each square has uniform marginal
under independent uniform $j,s,d$. Thus the mass of starts
in this case at which any of these squares fails to be good is
$o(1)$, **without** dividing by the proportion of this case.
The two $A$ squares share a $B$ reading. At each $i$ the first
box of $A_i$ shares $C_{s;j_i,j_{i+1}}$ with the first box
of $D_i$. The second box of $A_i$ shares $C_{t;j_i,j_{i+1}}$
with the first box of $E_i$. Hence if $A_0$ is balanced all
six are balanced. By propagation on each line (backwards on
the middle line), there are at most $(4h/3)^3$ candidate choices
for the entire display. This count is deterministic before
exposure. A box can carry several list readings.

The required $C$ comparisons are exactly the edges between
$j_i,j_{i+1}$ in each of columns $s,t$, using the specified
readings. These are two disjoint paths of length two on **six**
boxes. This remains true at order three, even though $s-d=t+d$.
Only the six permutations on these two columns enter the tests.
The probability for the fixed start of admitting any passing
choice is therefore at most
$$
                   (4h/3)^3(2/(h-1))^4=O(1/h).                   \tag{3}
$$

For $d\ne0$, $2d=0$ use just $(j,s,d)$ and $(j+d,s,d)$.
The same $B$ reading at $j+d$ determines the continuation.
The $C$ tests in the two columns now give one edge each on
four distinct boxes. The probability bound is
$(4h/3)(2/(h-1))^2=O(1/h)$. The excluded $d=0$ costs $1/m$.
Averaging these bounds on the **unconditional** start space
and applying Markov gives a host event of probability $1-o(1)$
on which the mass of starts admitting any of these choices is
$o(1)$. It excludes a positive fraction of balanced good squares,
even for colourings chosen after the permutations.

## 5. Conclusion

In particular for uniform $j,s,t$ the sign $B_{j;s,t}$ is
within $o(1)$ of a constant on average. Choose one reference
$s_0(j)$ per $j$ minimizing the mean distance to the other
$b$ readings up to flips. After absorbing those flips in $c$,
the board has the form
$$
                      b_j(u)\,\widetilde c_{j,s}(v)
$$
up to mean error $o(1)$. The two copies of each $b_j$ reading
cancel on every physical square. Sample a single uniform output
tag per name independently. The product of the resulting base
signs agrees in law with that of the approximating board on
uniform squares away from $s=t$, since at a fixed pivot the
two actual output tags are independent uniform and are reused
at the crosses. This contradicts the positive-product fraction
$1/15$ of [paired endpoint witnesses §6](paired-endpoint-witness.md).
This proves the exclusion required in §1.

The six-box comparisons suffice only for this gluing step. The
preceding rigidity and three-coordinate estimates here still
use eight-box independence.
