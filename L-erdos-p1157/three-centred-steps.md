# Arbitrary partial Latin bases with two uniform images in a filling

[PROOF, provisional hand proof] The local matrix estimate
uses the paired path idea from
[pruned returns](ramsey/pruned-returns.md) and
[lift profiles](lift-profiles.md). Here even the initial fillings
can be partial. Only the outputs are randomly relabelled. The two
cross tests may depend on the result. For the two matched arms the
allowed choices in §§3–4 are specified separately.

## 1. Statement

Let $B$ be *any* partial Latin table of order $m$. In each name
box $e$ prescribe a partial Latin filling on three fibres of size
$h$. Independently of these data relabel just the outputs inside
each box by a permutation $\pi_e$ with uniform ordered images of
two distinct letters. Use the same permutation on all candidates
in a given box. Let $n=mh$. All estimates below use full
denominators even on a partial base.

The discrepancy of interest compares the actual crossed matching
operator with the operator using two independent labels from
the same output fibre, as in
[centered output words §1](centred-output-words.md).
It is the matrix $T=A-A_0$ on physical $XY$ positions.
The following bounds hold, with $h=1$ understood separately as
zero discrepancy.

* With **six-wise independence** between the boxes and $m,h\to
  \infty$ at arbitrary relative rates, after exposure choose each
  arm from a prescribed list of at most $r$ candidates in its box.
  Even separate choices and a scalar in $[-1,1]$ for every directed
  name step are allowed. The supremum of the normalized bilinear
  discrepancy over these choices and all bounded cross tests has
  expected cube at most
  $$
           \frac{6}{m}+\frac{r^3 h}{(h-1)^{3/2}}.                  \tag{1}
  $$
  In particular $r^6=o(h)$ suffices. The menus may be arbitrary
  restrictions of one prescribed filling or unrelated partial
  Latin fillings.
* With **twelve-wise independence** between the boxes and a
  single filling fixed per box, $\|T\|_{\rm op}=o(1)$ in
  probability as $m\to\infty$ even at arbitrary bounded or
  unbounded $h$. Specifically
  $\mathbb E\|T\|_{\rm op}^6\le 8(6!)/m+72/m^2$.
  One may take simultaneous bounded physical cross tests, with
  the two matched arms fixed. For some bases eight-wise suffices
  for the bounded tests by [product compression](product-compression.md).

The operator norm in the second assertion is on the physical
positions. The first assertion is only on bounded tests. Neither
assertion gives comparison of every adaptive subtable without a
restriction on its matched arms.

## 2. A path with distinct boxes

The name vertices are boards $a=(i,l)$, including empty ones.
A label name $s$ gives the neighbour $b=(k,j)$ when both
$B(i,j)=B(k,l)=s$ exist. It acts by a partial involution.
Writing the two arm boxes as $e=(i,j)$ and $e'=(k,l)$, one
unnormalized centered step is the operator
$$
     L g=h^{-1}\sum_{z\mid s} D^e_z g^\top D^{e'}_z,\qquad
     D^e_z=M^e_z-F_e/h .
$$
Here $M^e_z$ uses the permuted matching in the specified candidate,
$F_e$ is its occupied shadow, and each summand uses the same $z$.
In the full operator the block is $L/m$. Both the normalization
and the identity as an actual-minus-independent difference hold
also for two different candidates. The Frobenius contraction
$\|L\|_{\rm op}\le1$ follows as in [base compression §2](base-compression.md).

For distinct boxes with independent permutations we claim
$$
 \mathbb E LL^*\preceq I/(h-1),\qquad
 \mathbb E L^*L\preceq I/(h-1),\qquad
 \mathbb E\|L_1\cdots L_j\|_{\rm HS}^2\le h^2/(h-1)^j              \tag{2}
$$
where the last estimate requires all $2j$ arm boxes distinct and
independent and the choices fixed. Indeed the covariance
$\mathbb E D_z D_w^\top$ in one box is a fixed matrix
$C\preceq I$ when $z=w$, and $-C/(h-1)$ otherwise since the
sum of the centered matrices is zero. The same holds for
$\mathbb E D_z^\top D_w$ with its own matrix. The two-image law
suffices, since inverse images have the same uniform pair
marginals. Vectorizing $L$ gives a tensor product
$D_z^e\otimes (D_z^{e'})^\top$ followed by the coordinate swap,
averaged over $z$. In the second moment the scalar is
$1/h+(1-1/h)/(h-1)^2=1/(h-1)$. Iterate the matrix inequality,
starting with dimension $h^2$, to prove (2). The bound holds
also if some steps use adjoints.

## 3. Three steps with choices after exposure

Write $V$ for any allowed directed operator in the first assertion,
including the scalar choices. It is a contraction by the block
bounds and the row and column sums of the name kernel, which
are at most one. For $u=p/n,v=q/n$ with $|p|,|q|\le1$,
$$
            |\langle u,Vv\rangle|^3
             \le\|Vv\|^3\le\|VV^*Vv\|
$$
by Jensen for $V^*V$. Each block of $v$ has norm at most $1/m$.
To bound the last squared norm, let
$Z_\omega$ be the maximum operator norm of a path product along
$\omega$, without the three factors $1/m$ and ignoring scalars.
Then
$$
        \|Vv\|^6\le\|VV^*Vv\|^2
             \le m^{-5}\sum_{\omega} Z_\omega^2,                   \tag{3}
$$
where missing moves give zero and the path sum has $m^2$
possible starts and $m^3$ lists of labels. Indeed the output
block at a start is bounded by $m^{-1}$ times its mean path
norm. This bound is
simultaneous in the choices of tests and candidates.

A path is good when the three labels are different and no step
is a self step. A repeated label costs at most $3/m$ and a self
step at most $3/m$, since at a given board at most one label
can fix it. On good paths there are six distinct boxes. The mean
of $Z_\omega^2$ is at most $r^6 h^2/(h-1)^3$ by the union sum
of (2) over the possible choices. This proves the **sixth**
moment estimate
$$
         \mathbb E\sup_{V,p,q}
          |n^{-2}\langle p,Vq\rangle|^6
                 \le 6/m+r^6 h^2/(h-1)^3 .                        \tag{4}
$$
For the stated cube bound remove the bad paths first. Their
operator norm costs at most $6/m$ by the same count from the
opposite end, since good paths are invariant under reversal.
Take the square root in expectation in (3) for the good part
alone. This proves (1).

## 4. Squaring the three-step path sum

For the single fixed table, $T=T^*$ and $T^3=G+R$ with $G$
the sum on good paths and $\|R\|_{\rm op}\le6/m$. In
$\|G\|_{\rm HS}^2$ two paths must have the same ends.
A box appearing only once gives a mean-zero centered matrix
independent of all others in the product, since at most twelve
boxes occur. Thus the two six-element box sets must coincide.
There are at most $m^5$ possible first paths. After them there
are at most $6!$ possible second paths since the ordered arms
of every step determine its two name boards. By (2) and Cauchy
the mean absolute Hilbert-Schmidt pairing before normalization
is at most $h^2/(h-1)^3\le4$. Hence
$$
                    \mathbb E\|G\|_{\rm HS}^2\le 4(6!)/m.
$$
This gives $\mathbb E\|T\|_{\rm op}^6\le 8(6!)/m+72/m^2$,
which suffices for §1.

## 5. Physical consequences

In the first assertion a choice of a candidate on each box is
allowed to depend on the entire outcome. Its physical occupied
shadow $F$ can thus be selected adaptively. Apply (1) with
$p=q=F$ and scalar one. In either assertion, with high probability
the normalized ordered count differs by $o(1)$ from
$$
 m^{-3}\sum_{i,k,j,l:\ B(i,j)=B(k,l)\ {\rm defined}}
       \mathbb E_{x,w,u,y} F_{ij}(x,u) F_{kl}(w,y)
                                 F_{il}(x,y) F_{kj}(w,u).
$$
This is obtained by averaging independent physical outputs
within the prescribed common name. Restrictions to any sets of
physical rows and columns are simultaneous, by using their
indicators at the two crosses, which already include every
endpoint of the two arms. Repeated actual arms cost at most
$1/n$. At any fixed positive lower bound in the model this gives
$\Omega(n^3)$ genuine four-sets using at most seven physical
letters. For instance on a full base, mean cut convergence of
the chosen $XY$ boards to a fixed $d>0$ gives model value
$d^4+o(1)$ by telescoping. There is no lower bound for that
model on an arbitrary partial base of unspecified density.

## 6. A positive family with arbitrary row and column restrictions

Here is a concrete case not requiring local cut convergence.
Assume $B$ is full. For each outcome of the menu choices suppose
there are row and column bijections on the fibres under which
all the selected occupied shadows contain the same bipartite
graph $D$ of density at least $\delta>0$. The bijection on a
given vertex fibre must work for all its incident cells. Both
the bijections and $D$ itself may depend on the outcome. Then
each of the $m^3$ terms in §5 is at least $\delta^4$, by the
ordinary rectangle bound for $D$, since the four physical inputs
are independent. Thus the ordered count is at least
$(\delta^4-o(1))n^3$, with distinct arms after the repetition
subtraction. The same proof works when $o(m^2)$ boards fail the
containment test, including missing base cells in a full base.
One may also allow $o(n^2)$ missing required positions overall,
because each of the four slots charges their mean proportion by
uniformity. This is a sufficient condition on the common physical
input labels. A positive density in each board individually does
not supply such labels.

For example with even orders, prescribe in each row fibre two
complementary half-sets. In half the incident boxes allow just
the first half of the rows, in the rest just the second half.
Each box can use the restriction of any full filling. A common
graph of fixed positive density would lose at least half its
required positions on average even after arbitrary common fibre
bijections.
