# Six independent affine relabellings can fail the seven-tag comparison

[PROOF, provisional hand proof] We use the observation of
[pivot obstruction §§3–5](ramsey/pivot-obstruction.md) that a
particular system of eight sign requirements separates a colour
profile from **every** seven-tag model. The new part here is a
distribution on the actual relabellings. Its projections onto any
six boxes are independent, with a uniform ordered pair of images in
each box. The construction uses affine permutations. With full
uniform permutation marginals the results in
[overlapping moves](ramsey/overlapping-moves.md) have different
hypotheses.

## 1. Statement

Let $G=\mathbb F_2^p$ have order $m=2^p$, $p\ge2$. Put $l=m/2$,
$R=6l+48$, $d=l+R$, $b=d+1$. Take $q$ a power of two tending to
infinity with $m$, for example $q=m$, and $H=\mathbb F_q^d$ of
order $h=q^d$. Use the addition table on $G$ with identical addition
fillings on $H$. There is a law on the output relabellings with
the following properties.

* Any six distinct boxes have independent uniform affine
  permutations of $H$ over $\mathbb F_q$. In particular any ordered
  pair of distinct images in each is uniform.
* With probability tending to one there is a colouring by at most
  32 colours whose ordered four-slot distribution at the output
  pivot has total variation distance at least $1/11000$ from every
  seven-tag model of [lift profiles §1](lift-profiles.md), even
  allowing arbitrary tag sizes. The conclusion persists if we
  discard repeated base rows.
* Even comparison with independently sampled output letters on
  just the two matched arms fails for post-exposure choices. In
  §6 we give the signed tests, including a crossed test of vanishing
  global endpoint discrepancy.

All four positions in a tested square are actual entries. These
are obstructions to statistical transfer. We do not obtain a mark
avoiding all four-sets, or even a monochromatic count bound.

## 2. A dimension inequality

Write $\pi:G\to Q=\mathbb F_2^2$ for the projection on two bits.
Use xor notation $0,1,2,3$ on $Q$. Set $D=\{0,3\}$, $E=\{1,2\}$,
and call the two inverse images left and right respectively. At
a fixed base output $s$ with $\pi s\in D$, join every left row $i$
to every right row $k$. Give edge $ik$ colour $t=s+i+k$ in the
$l$-element list $\mathcal T=\pi^{-1}E$. Every colour occurs once
at every vertex.

Restrict to at most six vertices, $a$ left and $a'$ right. Write
$Z$ for the space of edge coefficients over $\mathbb F_q$ summing
to zero at every vertex. When nonzero it has dimension
$c=(a-1)(a'-1)\le4$. Given a nonzero subspace $U\subset Z$ of
dimension $j$, let $L(U)$ be the span in $\mathbb F_q^{\mathcal T}$
of the rows of its elements, written in the edge colours and padded
by zeros. Let $L'(U)$ be the corresponding span for columns. Then
$$
                  \dim L(U)+\dim L'(U)\ge j+1 .                \tag{1}
$$
With two vertices on one side, a single star on that side determines
the whole flow. The other side contributes at least one dimension.
For $3$ by $3$, any two rows determine the flow, as do any two
columns. The two dimensions are thus at least $\lceil j/2\rceil$.
If equality in their sum with $j$ held, projection onto *any*
two rows would be onto $L(U)^2$. Hence the support of $L(U)$ would
lie in all three row colour sets. Two distinct common colours would
translate the three left names onto the same three right names, giving
a nonzero translation preserving a set of odd size. This is impossible.
A zero-sum row supported on at most one colour vanishes. This proves
(1) over every stated field.

## 3. Random free columns

A box indexed by row $i$ and output $s$ will have a $b$ by $d$
matrix $M_{i,s}=[C_{i,s}\mid A_{i,s}]$. First draw *all* the $b$
by $R$ matrices $A$ independently with iid uniform entries. For
each induced graph of §2 choose a basis $\lambda_1,\ldots,\lambda_c$
of $Z$. Test surjectivity of the linear map on vectors
$u_t,v_t\in\mathbb F_q^R$ given by
$$
 \left(\sum_{ik}\lambda_\alpha(ik)
           (A_{i,s}u_{s+i+k}+A_{k,s}v_{s+i+k})\right)_{\alpha=1}^c
            \in(\mathbb F_q^b)^c .                              \tag{2}
$$
The vector variables here are shared across the edges. At this
stage we are testing the map, without drawing its inputs.

For a nonzero left null vector $(z_\alpha)_{\alpha=1}^c$ of rank
$j$ (the $b$ by $c$ matrix of its columns), the row space, read in
the flow basis, is a $j$-space $U$. In one free column of the $A$'s,
the coefficients on the variables indexed by $t$ in the two lists
form a uniform vector in $L(U)\oplus L'(U)$. Indeed at each left
vertex a uniform $b$-vector produces the row of a uniform element
of $U$, and these vectors are independent across vertices, including
on the right. Consequently the probability of vanishing in all
columns is at most $q^{-R(j+1)}$. Factoring the matrix of the
$z_\alpha$ through dimension $j$ bounds the number of such candidates
by $q^{j(b+c)}$. As
$$
            j(b+c)-R(j+1)=j(l+1+c)-R\le-2l-28 ,
$$
all maps pass except with probability $O(m^7 q^{-2l-28})$.
Call this simultaneous event good.

## 4. Exact small marginals

If the event fails, fill all $C$ independently with iid uniform
entries. On the good event draw the two lists $u_t,v_t$ independently
uniformly, once for the whole table, and set
$$
            P_t=(e_t,u_t),\qquad Q_t=(e_t,v_t)\in H .
$$
Here $e_t$ are the $l$ coordinate vectors indexed by $\mathcal T$.
For every tested $s$, draw independent uniform $b$-vectors $w_{i,s}$
per vertex and $r_{ik,s}$ per edge, independent also across $s$.
Fix a nonzero binary linear functional $\chi$ on $\mathbb F_q$ and
$\gamma$ with $\chi(\gamma)=1$. Set
$\delta_{ik,s}=\gamma$ if $(\pi i,\pi k,\pi s)=(0,1,0)$ and zero
otherwise. Specify
$$
 \begin{split}
 M_{i,s}P_t&=w_{i,s}+r_{ik,s},\\
 M_{k,s}Q_t&=w_{k,s}+r_{ik,s}+\delta_{ik,s}e_b,
       \qquad t=s+i+k .                                        \tag{3}
 \end{split}
$$
Here $e_b$ is the last coordinate vector of the output space.
These equations set each column of $C$ once. At the untested $s$
use fresh iid uniform $C$.

**Conditional on all $A$**, the $C$ of any at most six boxes are
jointly iid uniform. To see this in the good case, first fix $u,v$.
An edge with just one end in the selected boxes contributes a
private uniform pad at that end. On internal edges the two endpoint
columns have one free pad and their sum. The latter sums, after the
known shifts, are the incidence coboundary of the vertex values
$w$. The image of this coboundary is exactly the annihilator of
$Z$ by matrix transposition. Thus the conditional law is uniform
subject precisely to the cycle sums in each selected graph. In
these constraints the shifts from $u,v$ are (2), in addition to
the fixed last-coordinate terms. At most one $s$ in the selection
has a cycle, since each needs at least four boxes. Its constraints
are jointly uniform by surjectivity, while every other selected
group has no constraints for any $u,v$. Averaging proves the claim.
The failure branch has exactly the same conditional marginals.
Since all $A$ were iid, the matrices $M$ in the selected boxes are
independent iid-entry matrices without conditioning.

At box $(i,s)$ put $B_{i,s}(a)=M_{i,s}^{\mathsf T}(a,1)$ for the
old output corresponding to a physical $a$. If the linear part is
singular, replace $B$ by a fresh independent uniform affine
permutation in that box. Conditional on nonsingularity it was
already uniform affine. These local operations preserve the exact
six-box law. Use $B^{-1}$ for the relabelling. The affine group is
transitive on ordered pairs of distinct points, giving the required
two-image law. The expected fraction $\eta$ of repaired boxes is at
most $\sum_{j=1}^d q^{-j}<1/(q-1)$ by successive independent columns.
In particular $\eta=o(1)$ in probability. No independence of repairs
conditional on the good event is required.

## 5. The four observed slots

On the good event, at each entry with row $(i,x)$, column $(j,y)$,
output $(s,a)$, use the colour $(I,J,\sigma)=(\pi i,\pi j,\sigma)$
with $S=I+J$. The sign is
$$
 \sigma=\begin{cases}
 (-1)^{\chi(w_{i,s}^{\mathsf T}(a,1))},&S\in D,\\
 (-1)^{\chi(P_s\cdot x+Q_s\cdot y)},&S\in E,\ I\in D,\\
 (-1)^{\chi(Q_s\cdot x+P_s\cdot y)},&S\in E,\ I\in E .
 \end{cases}                                                     \tag{4}
$$
The masks can be latent in the joint experiment. Success of the
experiment implies existence of a colouring of the resulting table.

Draw $i,k,s$ independently uniformly and use the actual matching
at $(s,a)$ with independent uniform $a,x,x'$. The matched columns
have physical coordinates $y=x+B_{i,s}(a)$,
$y'=x'+B_{k,s}(a)$. Take the slots in the order matched first,
then the cross in row $i$, then the cross in row $k$. On
$$
                  I_1\in D,\quad I_2\in E,\quad S_1\in D           \tag{5}
$$
the crossed output names are both $t=s+i+k$. In the product of the
two crossed signs the exponent is
$\chi(P_t\cdot B_{i,s}(a)+Q_t\cdot B_{k,s}(a))$. By (3), unless
a matched box was repaired, the product of **all four** signs is
$$
                  (-1)^{1_{\{(I_1,I_2,S_1)=(0,1,0)\}}}.           \tag{6}
$$
The unconditional probability $T$ of (5) with a failure of (6)
is at most $2\eta$. The row, column and matched output equalities
$I_1=I_3,J_1=J_4,S_1=S_2$ hold identically, with $I_1$ uniform.

Here are details of the separation, following
[pivot obstruction §§4–5](ramsey/pivot-obstruction.md). Include
repeated base rows with independent tag slots as there. Suppose
a model is within total variation $\epsilon<1/300$. Its sum $e$
of the three role error probabilities is at most $3\epsilon$.
Conditional on a base vertex and its tag, the two readings of its
role are iid. Predict the role by its conditional mode, at total
error at most $e$ across the three roles. On a single model cell
the three independent tags now give predictions $r,c,p$ satisfying
$r+c=p$ except at cost $e$. Replace each by its mode given the
name alone, at cost at most $e$ each since the other two give a
prediction independent of its own tag. The new functions satisfy
$R(i)+C(j)=P(i+j)$ except at cost $\zeta=4e$.

For each displacement $a_0$, the independent differences
$\Delta_{a_0}R(i),\Delta_{a_0}C(j)$ disagree with probability
at most $2\zeta$ by comparing cells $(i+a_0,j),(i,j+a_0)$. Thus
the first difference's mode $\phi(a_0)$ predicts both with errors
at most $2\zeta,4\zeta$. Since $6\zeta<1$, applying the first
estimate to three differences of $R$ along a two-step path proves
additivity of $\phi$. Averaging over the displacement gives
affine predictions $R_*=\phi+r_0,C_*=\phi+c_0$ up to these same
errors. Each matched slot has endpoint role error at most
$3e+6\zeta=27e$. The map is onto since $27e+\epsilon<1/2$.
Using these predicted roles and their sum $S_*$ in (5)–(6), with
the original model signs, costs at most $54e$.

Sample one tag per base vertex. Use them on cells with $S_*\in D$,
and use fresh output tags per cell with $S_*\in E$. Draw one sign
per cell according to the model. This realizes every predicted
test with its correct marginal law. Take a random linear section
$L$ of $\phi$ by choosing the images of $1,2$ independently
uniformly in their fibres. Translate its row and output copies by
independent uniform elements of $R_*^{-1}(0),S_*^{-1}(0)$
respectively. At each of the two predicted output roles in $D$,
test all four ordered edges from row roles $D$ to row roles $E$
on these copies. Each individual test has the uniform conditional
law at its three roles, since the row displacement is uniform on
its fibre and the translated first row and output are independent
uniform given the section. Each matched sign occurs twice.
For each fixed row and crossed label role in $E$, there is one
partner for each matched label role in $D$, so each crossed sign
also occurs twice. Exactly one required right side is negative.
At least one test fails, giving unconditional error at least
$1/64$ since each of the eight role triples has probability $1/64$.
Consequently
$$
                       163\epsilon+2\eta\ge 1/64 .                 \tag{7}
$$
This gives §1, including the version losing $O(1/m)$ from repeated
base rows. The palette size is fixed, so the separation holds
also in maximum coordinate distance with a changed constant.

## 6. Failure of an adaptive two-arm comparison

Restrict the signed product to $(I_1,I_2,S_1)=(0,1,0)$ by masking
the matched slots. At the crosses take just (4) with the
corresponding row side and $S\in E$, zero elsewhere. The actual
mean is $-1/64+o(1)$ in probability. Each crossed test $f$ satisfies
$$
 \sup_{|U|,|V|,|W|\le1}
 \left|\mathbb E_{i,j,x,y} f_{ij}(x,y) U_i(x)V_j(y)W_{ij}\right|
 \le 1/m .                                                       \tag{8}
$$
Indeed at fixed $i$ the first endpoint frequencies used as $j$
varies are distinct by the coordinate vectors in §4. The same
holds at fixed $j$ for the second frequencies on the specified
row side. The characters are orthogonal since $\chi$ is nonzero.
Apply Bessel separately at every row and column and then Cauchy
over the cells.

If the matched outputs are drawn independently inside the common
fibre, the same signed mean is $o(1)$ in probability. For unrepaired
boxes average the two independent characters in the physical
outputs. By (3) the first vanishes unless the first $d$ coordinates
of $r_{ik,s}$ vanish. The expected fraction of such exceptional
descriptions on the good event is at most $q^{-d}$. Repaired
boxes cost at most $2\eta$. Thus (8) does not suffice to discard
these crosses for arbitrary adaptive arms.

The matched signs in (4) are affine characters of the **old** output
since all final maps are affine permutations. In particular at
most $2h$ possible signs per prescribed box suffice, even when
the menu must be specified on the original letters. Equivalently
one can use the two half-set indicators for each frequency, with
constant indicators included. Expanding the two matched signs gives
a discrepancy at least $1/256-o(1)$ in absolute value for some
pair of such subtable choices against the same signed crosses.
This leaves the gap between the small menus in
[three centered steps (1)](three-centred-steps.md) and linear size.
The discrepancy here does not contradict the positive result
with prescribed small menus.
