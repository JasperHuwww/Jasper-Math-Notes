# Arbitrary prescribed fillings at eight independent boxes

[PROOF, provisional hand proof] This removes the return and
agreement assumptions from [the previous criterion](endpoint-guide.md).
We retain a common randomized output with uniform pairs of images.
The proof uses the actual common pivot at every move. It does not
assume closeness of all four-slot profiles.

## 1. Statement

Let $r=j-s$ be the full Latin base of an arbitrary finite abelian
group of order $m$. Use **any prescribed full Latin fillings** of
order $h$, $n=mh$. Before any mark is selected, in every box
relabel just the output $V$ of name $s$. Require uniform ordered
images of distinct pairs within each permutation, and independence
of the permutations on every list of at most eight distinct boxes.
The fillings, the permutation laws at individual boxes and any
further dependence among boxes may vary with the two orders.

There are absolute $\epsilon,c>0$ such that as $m,h\to\infty$ at
arbitrary relative growth, with probability tending to one
**every** mark of density at least $1/2-\epsilon$ contains at
least $c n^3$ unordered four-sets using **exactly seven physical
vertices at each of the two unshuffled pivots**, counted
separately. Equivalently at either specified input pivot $P$,
with the other input denoted by $U$, they have the form
$$
          (p,u,v),\quad (p,u',v'),\quad
          (p',u,v'),\quad (p'',u',v),
$$
with three distinct pivots and both endpoint pairs distinct.
There is no assertion at $V$.

The new step below actually concerns **any full Latin base**
and board signs $f(u,v)$ satisfying
$$
        f(u,v) f(u,H_p u) f(H_p^{-1}v,v)
                        f(H_p^{-1}v,H_pu)=-1                      \tag{1}
$$
apart from $o(1)$ of uniform independent $p,u,v$. Here $H_p$
is the matching at $p$, and $s=Q_r(j)$ on a base entry. With
high probability, (1) forces $f$ within $o(1)$ in normalized
Hamming distance of sign products on the individual boards
$U_j\times V_s$. The factors may depend on both names. In fact
only the four-corner transport identity in §3 is used for most
of the proof.

We argue along sequences and all test estimates are on the
uncoloured host. The alternatives use a deterministic scalar
$\rho$ depending only on the prescribed fillings.

## 2. A two-point operator before exposure

A permutation between two sets of the same size also denotes
its pushforward on functions, with probability $L^2$ norm. For
$p=(r,a)$ put
$$
 H_{r,j,a}=\pi_{rj} H^0_{r,j,a}:U_j\longrightarrow V_{Q_r(j)},
 \quad T_{r,j}^{ab}=H_{r,j,b}^{-1}H_{r,j,a}.
$$
The relative permutation $T$ uses only prescribed data because
the output relabelling cancels. Put
$$
  A_{r,jk}=\mathbb E_{a,b} T_{r,j}^{ab}\otimes T_{r,k}^{ab},
  \qquad A_j=\mathbb E_r A_{r,jj},
  \qquad \rho=h^{-1}\mathbb E_j\operatorname{tr} A_j^2.         \tag{2}
$$
These are positive semidefinite contractions, as each is a Gram
or an average of Grams. The entries of $A_j$ are nonnegative
and at most $1/h$, since for fixed $r,a$ the random $b$ makes
the first image uniform. Row and column sums are one. Its trace
is $h$, because the relative move has no fixed points at $a\ne b$.
In particular $0\le\rho\le1$.

We will use
$$
    \mathbb E_{j,k,r,r'}\operatorname{tr}(A_{r,jk} A_{r',jk})
                                \le h\rho .                      \tag{3}
$$
For fixed $r,r',a,b,c,d$, the trace contribution is
$L_j L_k$, where $L_j$ counts fixed points of
$T_{r,j}^{ab}T_{r',j}^{cd}$. Average over $j,k$ using
$(\mathbb E_j L_j)^2\le\mathbb E_j L_j^2$, then integrate the
remaining variables. All these traces are nonnegative, so
discarding terms in full denominators is allowed.

## 3. Two ways to repeat a name

Write $F$ for the product of $f$ on a rectangle, as in
[endpoint rigidity §3](endpoint-rigidity.md). Use states
$$
      S=(j,j;s,t),\quad s\ne t,\qquad
      D=(l,k;z,z),\quad l\ne k .
$$
A state uses four independent uniform physical letters in
its indicated fibres, including when a name repeats. In full
averages $j,s,t$ or $l,k,z$ are independent uniform, giving
omitted states cost $1/m$. At pivot name $r$ the map on states
sends $S$ to $D$ with
$$
       l=Q_r^{-1}(s),\qquad k=Q_r^{-1}(t),\qquad z=Q_r(j).
$$
It is a bijection of the two state sets. At tag $a$ the map on
physical variables sends
$(u,u';v,v')$ to $(H_p^{-1}v,H_p^{-1}v';H_p u,H_p u')$.
Write $P_r^S$ for the pushforward averaged over $a$, and
$G_r^S=(P_r^S)^*P_r^S$. Use the analogous notation in the
reverse direction, so
$$
                   P_r^S(P_r^S)^*=G_r^D.                        \tag{4}
$$
Each operator acts at a single state. In (4) the two states
correspond under that $r$.

On $S$ let $L$ remove just the joint constant in the two $V$
slots at each fixed $U$ pair. On $D$ remove the joint constant
in the two $U$ slots. The projections are intertwined by every
move. Write $X_S=L F_S$ and $Y_D=L F_D$; their norms are at
most one. Equation (1) applied at the four corners and multiplied
gives
$$
 \mathbb E_{S,r}\|P_r^S X_S-Y_D\|_2^2=o(1),\qquad
 \mathbb E_{S,r}\|(I-G_r^S)X_S\|_2^2=o(1),                       \tag{5}
$$
and similarly on $D$. Indeed each corner marginal is uniform
before omitting states. The four matched unary factors occur
twice. The mean square bound holds before averaging over $a$,
and in reverse by bijectivity. Contract and use the triangle
inequality to obtain the Gram bound. The mean squared change of
$X_S$ under an individual relative move with two independent
tags is also $o(1)$, by the same argument before averaging.
We need
$$
                         \mathbb E_S\|X_S\|_2^2=o(1).             \tag{6}
$$
This suffices for rank-one approximation by
[endpoint rigidity (6)](endpoint-rigidity.md).


## 4. A deterministic subspace at the repeated output

For a fixed $D=(l,k;z,z)$ let
$$
      M_D=\mathbb E_r\mathbb E_{\rm host}G_r^D,\qquad
      \widehat M_D=\mathbb E_r G_r^D,\qquad
      E_D=1_{\{M_D>h^{-2/3}\}},\qquad J_D=I-E_D .
$$
Here $E_D$ is the spectral projection. It uses only the individual
box laws and the prescribed fillings. These operators preserve the
two types specified by $L$ and $I-L$. From equal tags in the
Gram expansion, $M_D=I/h+N_D$. The remaining matrix $N_D$ is
entrywise nonnegative and symmetric. Its diagonal is zero by
Latin uniqueness. In particular
$$
     \operatorname{tr} M_D=h^3,\qquad
     \operatorname{rank} E_D\le h^{11/3}.                         \tag{7}
$$
We will separately need the following two facts.

**Concentration of the field.** With high probability (5)
implies
$$
                  \mathbb E_D\|J_D Y_D\|_2^2=o(1).               \tag{8}
$$
For each $r$ the only shuffle in $G_r^D$ is at the repeated
name $z$. Its two target shuffles cancel. Thus the Grams are
independent for any eight distinct $r$. Compress them by $J_D$.
The compressed positive contractions have means whose **average**
is at most $h^{-2/3}I$. For clarity the eight-factor product
argument gives
$$
 \mathbb E_{\rm host}\|J_D\widehat M_D J_D\|^8
             \le 28/m+\big(h^4(h^{-2/3})^8\big)^{1/2}
             =28/m+h^{-2/3}.                                    \tag{9}
$$
Expand the power and take norms. For repeated indices bound
the operator norm by one. For distinct indices take the square
root of the expected squared Hilbert–Schmidt norm of the
product. To bound the mean square in full denominators use
independent fresh draws of each factor at its sampled index.
This agrees on the distinct tuples and adds nonnegative costs
on the others. Now all indices are averaged independently and
one integrates from an end using that the square of a positive
contraction is bounded by itself. This proves (9) without
an individual mean bound.

Average (9) over $D$ and apply Markov. Since
$\|J_D\widehat M_D\|^2\le\|J_D\widehat M_D J_D\|$, the estimate
$Y_D=\widehat M_D Y_D+o_{L^2}(1)$ from (5) proves (8).
No independence conditioned on this good event will be used.

**Trace on the retained space.** In full denominators,
$$
  \mathbb E_D\operatorname{tr}N_D^2\le 2h^2\rho,\qquad
  \mathbb E_D\operatorname{tr}(E_D M_D^2)
                         \le 4h^2\rho+2h^{5/3}.                 \tag{10}
$$
To expand $N_D^2$, take two independent draws of a Gram from its
mean, with both tag pairs unequal. The latter condition denotes
deletion of equal tags with no renormalization. Even if the two
pivot names coincide, use independent copies of their shuffles
here since this is a product of **expectations**. The $U$ part
of the trace is $L_l L_k$ as in (3). The $V$ part is the
square of the fixed point count of the product of two independently
conjugated derangements. Freeze one of them. The other sends each
given letter uniformly off itself by two-image uniformity, so the
expected fixed point count is at most $h/(h-1)$. The expected
square is at most $h^2/(h-1)\le 2h$ by the trivial maximum $h$.
The $U$ part is deterministic at fixed indices and tags.
Integrate using (3), dropping restrictions there by nonnegativity.
This proves the first bound of (10). The second follows from
$(N_D+I/h)^2\preceq2N_D^2+2I/h^2$ and (7).

The projection in (10) matters. The scalar term in the full
$\operatorname{tr} M_D^2$ is $h^2$ from two equal tag pairs.
Without restricting the space this term survives the normalization
in the next step even when $\rho\to0$.

## 5. A bridge consuming eight boxes when $\rho$ is small

Take independent uniform pivot names $r_0,r_1,r_2,r_3$. Move
from $S$ to $D$ at $r_0$. On the range of $L$ consider
$$
      B=G_{r_3}^{D}\, E_D\,P_{r_0}^S\,G_{r_1}^S\,G_{r_2}^S .      \tag{11}
$$
Set $B=0$ on omitted states or when any two pivot names coincide,
at cost $O(1/m)$ in the comparison with the fields. We claim
$$
     \mathbb E_{\rm host,S,\mathbf r}\|B\|_{\rm HS}^2
                           \le 16\rho+8h^{-1/3}.                 \tag{12}
$$
Here is the list of shuffles in (11).

* Each of $G_{r_1}^S,G_{r_2}^S$ uses only two, corresponding
  to the two distinct $V$ names. The target shuffle cancels.
* $P_{r_0}^S$ uses at most three shuffles since the two $U$
  names agree.
* $G_{r_3}^D$ uses just one shuffle since the two $V$ names
  agree. Its two target shuffles cancel.

The lists are disjoint between different $r$ by the pivot name.
Repeated use inside one list does not require independence.
The deterministic $E_D$ costs no shuffle. In particular the
matrices at the four different names are independent before
any good event is imposed. On $L$ the two source Grams have
$\mathbb E_{\rm host}G_{r_i}^S\preceq 2I/h$ by
[endpoint rigidity §4](endpoint-rigidity.md), with the whole
$U$ pair space. Explicitly at distinct tags each centered $V$
factor sees a conjugated derangement with expectation $-I/(h-1)$,
and the other factors are independent or deterministic.

Integrate the squared Hilbert–Schmidt norm from the right, using
$G^2\preceq G$, and then $(G_{r_3}^D)^2\preceq G_{r_3}^D$.
By (4) the expected square at fixed retained indices is at most
$$
  \frac4{h^2}\operatorname{tr}\left(
   E_D(\mathbb E_{\rm host}G_{r_3}^D)E_D
                           (\mathbb E_{\rm host}G_{r_0}^D)\right).
$$
The trace can be taken on the full tensor. Its complementary
summand is nonnegative by positivity. For fixed $r_0$ change
$S$ to $D$ by the bijection of §3. Extend the sum to all
$r_0,r_3$ by nonnegativity of the displayed trace of a product
of positive matrices. This extension still uses the two separate
expectations. Its average is
$4h^{-2}\mathbb E_D\operatorname{tr}(E_D M_D^2)$
since $E_D$ commutes with $M_D$. This proves (12).

When $\rho=o(1)$, (12) gives $\mathbb E_{S,\mathbf r}\|B\|^2=o(1)$
in probability, for the operator norm. On the other hand
(5), (8) and contraction at each step give
$$
                   \mathbb E_{S,\mathbf r}
                        \|B X_S-Y_D\|_2^2=o(1).                  \tag{13}
$$
Indeed the two source Grams each almost preserve $X_S$, the
middle move sends it near $Y_D$, and then both $E_D$ and the
last Gram almost preserve $Y_D$. Each comparison uses its own
marginal before removing the exceptional indices. The fields
can be selected after all permutations are exposed. Equation
(13) first gives $\mathbb E_D\|Y_D\|_2^2=o(1)$ and the reverse
direction of (5) gives (6).

## 6. Large $\rho$ supplies the old criterion

Suppose $\rho$ is bounded below. We give an elementary partition
argument to use [return endpoint §§2,6](return-endpoint.md).
At each name set $A=A_j$ on $h^2$ points. At each of $h$
independent rounds choose a uniform point $z$. Independently
for each $x$, mark it in that round with probability $hA(x,z)$.
The label of $x$ is its first successful round, giving all
unsuccessful points distinct private labels.

In one round the marginal success probability is $1/h$ and for
distinct $x,y$ the joint probability is $A^2(x,y)$. Hence the
probability of label equality lies between
$h A^2(x,y)/8$ and $h A^2(x,y)$ for $h\ge4$. For the lower bound
use $(1-2/h)^{h-1}\ge1/8$ for no earlier success of either
point, or sum the geometric series. The lower bound also holds
on the diagonal since $A^2(x,x)\le1/h$. The expected fraction
of uniformly sampled ordered pairs with equal labels is at most
$1/h^2+1/h$, using the row sums of $A^2$. If some class has
size greater than $h^{-1/4}h^2$ replace the entire partition by
singletons. The probability of this change is $O(h^{-1/2})$.

The expected return mass under $A$ after this adjustment is at
least
$$
 \frac1{8h}\operatorname{tr}A^3-O(h^{-1/2})
       \ \ge\ \frac18\left(\frac{\operatorname{tr} A^2}h\right)^2
                  -O(h^{-1/2}),                                 \tag{14}
$$
by trace Cauchy and $\operatorname{tr}A=h$. Average over $j$
and choose partitions attaining at least the mean before exposing
the host. Jensen gives the old return criterion with mean at
least $\rho^2/8-O(h^{-1/2})$. That proof gives (6) in this case
as well. Only the implication from large trace to positive return is
needed. A coarser partition can have large return even when
the trace is small.

## 7. Conclusion

In any sequence pass to a subsequence where $\rho$ converges.
At zero use §5 and otherwise §6. Consequently, with high
probability there is no adaptive sequence satisfying (1) with
a fixed positive mean distance to boardwise rank-one signs. This
is the claimed rigidity on arbitrary full bases. For example
the passage to sequences may be implemented by taking vanishing
tolerances for (1) and a fixed distance floor. Failure probability
bounded below would allow a choice of one failing colouring
on each of a subsequence of good outcomes.

For the abelian statement first suppose the normalized four-mark
probability tends to zero at a specified unshuffled pivot with
mark density at least $1/2-o(1)$. By
[half endpoint witnesses §§2–4](half-endpoint-witness.md) the
complement gives a vanishing probability too. This uses the
[relative cap](lift-shadow-cap.md) and its base recurrence input
via tetrahedron removal. [Endpoint rigidity §2](endpoint-rigidity.md)
now gives (1) by positivity of the abelian crossed-pair test.
Apply the new rigidity, then the list propagation and fifteen
corner tests of [one endpoint witnesses §§2–5](one-endpoint-witness.md).
This contradicts (1). The latter gluing uses boardwise rank one
and imposes no further assumption on the fillings.

The uncoloured fraction of descriptions with a base repetition
or fewer than seven vertices is $o(1)$ with high probability
by [paired endpoint witnesses §1](paired-endpoint-witness.md).
Every unordered set has bounded multiplicity. Thus a contradiction
also follows for vanishing normalized counts of unordered exact
seven-vertex witnesses. If absolute constants in §1 did not exist,
take density deficits and normalized count thresholds tending
to zero and for each choose arbitrarily large orders with
failure probability bounded below by some positive constant
depending on that threshold. For the uniformity of this last
step see §8. Exchange the two unshuffled axes and intersect the
good events to obtain the two conclusions simultaneously.

## 8. Why one needs a uniformity argument

There is a distinction between excluding vanishing counts in
probability and having **fixed** positive constants with failure
probability tending to zero. A priori the exceptional probability
allowed by (12) could be small but fixed when $\rho$ is small but
fixed. We give the additional argument here. It proves §1 even
for failure probabilities depending arbitrarily on the desired
constants. Sections 9–12 below together with §§2–4 can be used
directly, skipping the large-return argument in §6.

Fix two positive thresholds $\lambda,\theta<1$. They may be
arbitrarily small constants. For distinct names $l,k$ put
$A=\mathbb E_r A_{r,lk}$ on the $h^2$ pairs $x\in U_l\times U_k$.
At fixed $r$ consider the prescribed forward maps on this pair,
$$
  H_a^0 x=(H^0_{r,l,a}x_1,H^0_{r,k,a}x_2)=q .
$$
Here and below $q$ is a pair of **old** output letters. At
fixed $r,q$ the inverses $x=(H_a^0)^{-1}q$ over $a$ are $h$
distinct points by Latin uniqueness. Let $\mu_{r,q}$ be their
uniform law. Then
$$
   A(x,y)=\mathbb E_{r,a}\mu_{r,H_a^0 x}(y),\qquad
   C_y=\{x:A(x,y)\ge\lambda/h\},\qquad |C_y|\le h/\lambda .
$$
Define the discarded incidence indicator at $x,q$ by
$$
  b_{r,q}(x)=\sum_y\mu_{r,q}(y)1_{C_y}(x),\qquad
  d_{r,q}(x)=1_{\{b_{r,q}(x)\ge\theta\}},\qquad
  w_{lk}(x)=\mathbb E_{r,a} d_{r,H_a^0 x}(x).                    \tag{15}
$$
This rule looks at one forward incidence. It does not discard
a pair of tags after forming a Gram. Put $w_{ll}=0$ and let
$\beta=\mathbb E_{l,k,x}w_{lk}(x)$.

The two estimates we need are:

* the mean squared norm cost in (12), with the last move
  restricted to retained incidences, is at most
  $O(\sqrt{\lambda+\theta}+h^{-1/6})$;
* for fixed thresholds, the discarded incidences have vanishing
  pairing against the appropriate centered fields. The resulting
  weight $w$ is bounded by one even when the thresholds are very
  small.

In particular the first estimate does not need $\rho=o(1)$.
The precision of the second can be chosen after fixing the
thresholds and before taking the two sizes large.

## 9. Squared trace of the retained incidences

In (11) use as last factor the forward averaged move out of
$D$ at $r_3$ retaining weight $1-d$ in each summand, in place
of $G_{r_3}^D$. The indicator uses the $U_l,U_k$ inputs of
$D$ and the corresponding old outputs. Denote the retained
move by $R_{r_3}^D$ and the resulting operator by $B_*$. These
are still contractions. The squared norm uses the Gram
$(R_{r_3}^D)^* R_{r_3}^D$. Its target shuffles cancel, since the
indicator uses the **old** outputs. Thus only one shuffle is
used for this Gram as before. If calculating $B_*$ itself one
can also undo the two target shuffles by a left isometry.
For the bound we only use the Gram.

In the $U$ pair matrix $A$ insert the two retention factors,
one on each of the incidences meeting $q$, to get
$$
   A_*(x,y)=\mathbb E_{r,a}
    (1-d_{r,q}(x))\mu_{r,q}(y)(1-d_{r,q}(y)),\qquad q=H_a^0x .
$$
It is symmetric, positive semidefinite and bounded by $A$
entrywise. Since $A(x,y)\le 1/h$, we have
$$
                \operatorname{tr} A_*^2\le(\lambda+\theta)h .    \tag{16}
$$
Indeed at fixed $x$, summing $A_*(x,y)$ over $y$ with
$A(x,y)\ge\lambda/h$ costs at most $\theta$ by (15). Use the
bound $1/h$ on this set and $\lambda/h$ on its complement in
the squared row sum, then sum over $x$.

Write $M_{*,D}$ for the expected retained Gram averaged over $r$.
Its equal-tag part is a diagonal matrix between zero and $I/h$.
The remainder $N_{*,D}$ is symmetric and entrywise nonnegative.
The calculation of (10) gives
$$
     \operatorname{tr}N_{*,D}^2\le 2h\operatorname{tr} A_*^2 .
$$
In detail at unequal tags the $U$ factor is a partial permutation
matrix with the two retention indicators, independent of all
shuffles. The trace of its product with the second such matrix
is nonnegative. The $V$ trace in expectation is at most $2h$
at fixed tags as before. Keeping also the equal tags in the
$U$ bound gives $\operatorname{tr} A_*^2$. Therefore
$$
     \|E_D M_{*,D} E_D\|_{\rm HS}^2
                      \le 4h^2(\lambda+\theta)+2h^{5/3}.         \tag{17}
$$

The source integration and change of variables in §5 yield
$$
 \begin{split}
 \mathbb E_{\rm host,S,\mathbf r}\|B_*\|_{\rm HS}^2
  &\le 4h^{-2}\mathbb E_D
       \operatorname{tr}(E_D M_{*,D} E_D M_D)\\
  &\le 4\sqrt{(4(\lambda+\theta)+2h^{-1/3})
                       (4\rho+2h^{-1/3})}.                      \tag{18}
 \end{split}
$$
Use trace Cauchy, (10) and (17) for the second inequality.
The deterministic projection is still computed from the
**unrestricted** $M_D$.

If $\beta=o(1)$ along a sequence, using $B_*$ in place of
$B$ in the field comparison loses $o(1)$ in mean square.
In fact $|Y_D|\le2$, so the squared norm of the discarded
forward move on $Y_D$ is at most four times the conditional
discarded mass by Jensen. The full forward move on $Y_D$
approximates the next $X$ field by (5), and this next state
is uniform by bijectivity at $r_3$. Thus (6) follows if also
$\mathbb E_{S,\mathbf r}\|B_*\|_{\rm HS}^2=o(1)$ on the sampled
outcomes.

## 10. Detecting the discarded mass on distinct output names

We now repeat the field argument on states $(l,k;s,t)$ with
**both** $l\ne k$ and $s\ne t$. For these states use $X$
for the four-corner product after removal of the joint constant
in the two $V$ letters. On the other side use $Y$ after removing
the corresponding joint constant on the two $U$ letters. Equation
(5) and its individual-tag version hold here also, since the
four corner marginals are uniform before deleting coincidences.
The discarded move $P^{\rm bad}_r$ at these states uses the
same rule (15) on the $U$ pair. In particular that rule is
independent of the two $V$ names.

We claim that for fixed $\lambda,\theta$ with high probability
$$
                 \mathbb E_{\rm states,r}\|P^{\rm bad}_r X\|_2^2
                            =o(1)                               \tag{19}
$$
uniformly for the stated fields, **without** needing (1).
In fact this holds for any $X$ bounded by two and centered as
above. Use, with a zero quotient at $b=0$,
$$
  d_{r,q}(x)=\sum_{y:\mu_{r,q}(y)>0}\frac1h\,
               1_{C_y}(x)\frac{d_{r,q}(x)}{b_{r,q}(x)} .
$$
At fixed physical target the old $q$ is fixed, even across
the average over $a$. Hence Jensen on the $h$ choices of $y$
gives
$$
            \|P_r^{\rm bad}X\|_2^2
                \le \frac{1}{h\theta^2}
                      \sum_y\|P_{r,y}1_{C_y}X\|_2^2,            \tag{20}
$$
where $P_{r,y}$ is the averaged move with weight
$\theta\,d_{r,q}(x)/b_{r,q}(x)$ and the condition
$\mu_{r,q}(y)>0$. These weights lie in $[0,1]$ and depend
only on the old $U$-side data (including its old outputs).
The set $C_y$ does **not** depend on $r$.

On inputs restricted to $C_y$ and the centered $V$ space, the
Grams of these maps are positive contractions. At different tags
their $U$ components are deterministic contractions and their
$V$ components are conjugated derangements from two independent
boxes. All target shuffles cancel, just as in §5, including
when a target box is among the two source boxes. Thus the
expected Gram is at most $2I/h$ on this space. The four-factor
bound on dimension $|C_y|h^2\le h^3/\lambda$ gives
$$
   \mathbb E_{\rm host}
    \left\|\mathbb E_r 1_{C_y}P_{r,y}^*P_{r,y}1_{C_y}\right\|^4
              \le 6/m + 4/\sqrt{\lambda h} .                    \tag{21}
$$
As usual the norm is restricted to the indicated centered space.
Furthermore $\|1_{C_y}X\|_2^2\le4|C_y|/h^2$ in the original
normalization. Inserting this in (20), summing and using
$\sum_y |C_y|\le h^3/\lambda$, gives a bound in expectation
for the supremum in (19) of
$$
       \frac4{\lambda\theta^2}\left(6/m+4/\sqrt{\lambda h}\right)^{1/4}.
$$
Markov proves (19). Both the averaging over $y$ at the **target**
and the restriction on the **source** are used in (20)–(21).
There is no union bound over the $h^2$ sets.

## 11. Consequence of positive discarded mass

Test (19) against the corresponding $Y$ fields at the targets of
the moves. By the individual-tag version of (5), the resulting
pairing differs from the weighted input square by $o(1)$.
This replacement costs the original error with a bounded weight,
without any factor involving $\lambda,\theta$. Hence
$$
 \mathbb E_{l,k,s,t,x,v,v'} w_{lk}(x)\,|X(x,v,v')|^2=o(1),       \tag{22}
$$
restoring the diagonal $s=t$ at negligible cost. $X$ is defined
by the same formula also for the restored states. If
$K_t(x)=\mathbb E_{v'\in V_t} f(x_1,v')f(x_2,v')$, the averaged
square of $X$ at $x$ is $1-(\mathbb E_t K_t(x)^2)^2$. In
particular
$\mathbb E_{l,k,t,x} w_{lk}(x)(1-K_t(x)^2)=o(1)$.

Use a uniform pivot again, physically matching $x_1,x_2$ to
$z_1,z_2$ of names $s,s'$ and putting $i=Q_r^{-1}(t)$.
Equation (1) at $x_1,v'$ and $x_2,v'$ gives, after multiplying
and squaring the mean, the replacement
$$
 K_t(x)^2
    =\left(\mathbb E_{u\in U_i} f(u,z_1)f(u,z_2)\right)^2
              +o_{L^1}(1).                                      \tag{23}
$$
The individual marginals are uniform, and the two extra signs
at $x_1,x_2$ are independent of $v'$. The common matched sign
at $v'$ cancels. The error remains valid against $w\le1$.

After changing variables, $s,s',i,r$ are independently uniform
in full denominators. For $s\ne s'$ let $W_{ss'}(z_1,z_2)$ be
the average over $r,a$ of $w_{lk}$ read at the inverse images
of those letters, with $l=Q_r^{-1}s,k=Q_r^{-1}s'$. Put
$w^0_{ss'}=\mathbb E_{z_1,z_2}W_{ss'}$, and set both arrays
zero when $s=s'$. This mean is deterministic. At fixed $s,s'$
the two independent permutations used in one summand make its
pointwise expectation its spatial mean. Two different $r$ use
disjoint pairs of boxes. Consequently
$$
        \mathbb E_{\rm host,s,s',z_1,z_2}|W_{ss'}-w^0_{ss'}|^2
                              \le 1/m,\qquad
        \mathbb E_{s,s'}w^0_{ss'}=\beta.                          \tag{24}
$$
This step works even against the adaptive bracket of (23).

For a board $U_i\times V_s$ put $B_{is}$ equal to its mean
four-corner product with independent rows and columns. At
fixed $i,s,s'$, the mean of the square in (23) is at most
$\sqrt{B_{is} B_{is'}}\le\sqrt{B_{is}}$ by Cauchy on the two
row Gram kernels. Thus, writing $b_s=\mathbb E_{s'}w^0_{ss'}$,
$$
                     \mathbb E_{i,s} b_s(1-B_{is})=o(1).          \tag{25}
$$
The rank-one sign distance $d_{is}$ satisfies
$d_{is}\le(1-B_{is})/2$ by best row selection. From (1),
$d_{j,t}\le d_{i,s}$ up to mean absolute error in the positive
part, with $i=Q_r^{-1}t$ and $s=Q_r(j)$. Indeed at fixed pivot
the two additional signs are separate factors and the two
moves are bijections. Multiply by $b_s$ and average over $r,j,t$.
The name $s$ is uniform independent of $j,t$ and $i,s$ are
uniform independent. This gives
$$
                     \beta\,\mathbb E_{j,t} d_{jt}=o(1).          \tag{26}
$$
No lower bound on every individual name weight is required.

## 12. Order of limits for fixed absolute constants

Suppose §1 fails. By symmetry and a union bound we can fix
the offending pivot after passing to a subsequence. For each
index $i\to\infty$ there is some $p_i>0$ and arbitrarily large
orders of both sizes with failure probability at least $p_i$
at density deficit and normalized count threshold both $1/i$.
We allow $p_i$ to tend to zero arbitrarily fast.

First choose $\lambda_i,\theta_i>0$ so small that the limiting
upper bound in (18), using $\rho\le1$, is less than $p_i/(8i)$.
Then take an offending pair of orders sufficiently large that
the bound is at most $p_i/(4i)$. By Markov the realized state
average in (18) is at most $1/i$ outside probability $p_i/4$.
All the other tests, including (9), (19), (24), the two walks
of half endpoint witnesses, the single-board comparison, the
list tests and the intercalate bound have vanishing errors in
probability for fixed thresholds. Choose the orders sufficiently
large for all their errors to be at most $1/i$ outside further
probability $p_i/4$. These tests are on the host. The trilinear
and cap arguments only need convergence along the selected
sequence, with no error multiplied by inverse powers of the
new thresholds after (19).

Thus choose one failing outcome in each of these intersections
and then a failing mark. By §7 we get (1). By the single-pivot
list argument a subsequence with mean board distance tending
to zero is impossible. Equation (26) now forces $\beta\to0$.
By (18)–(19) and the last paragraph of §9 we have (6), again
giving boardwise rank one. This contradiction proves the fixed
constants with vanishing failure probability.

The same quantifier argument works for the rigidity implication
on a general base, prescribing any fixed floor on mean board
distance and obtaining a fixed allowed failure fraction in (1).
This last implication does not use base recurrence or positivity.
