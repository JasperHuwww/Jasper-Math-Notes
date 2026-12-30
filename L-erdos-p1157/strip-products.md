# Signed comparisons on probe strips and powers of the input sign

[PROOF, provisional hand proof] This continues
[two representation tests](two-representation-tests.md). The strip
may vary freely with the middle label. The resulting signed inequality
can be multiplied on a fixed simple bipartite graph. In particular
one obtains a rank test on arbitrary dense sets of probe tuples, at
the **same rank for every fixed degree**. A single fresh matching
changes the part on which the tuples live.

A stronger right side in (2) is given by
[both equal types (6)](both-equal-types.md).

## 1. Setup and conclusions

Let $E\subset X\times Y\times Z$ be a partial Latin square of order
$n$ in the half regime, with $N=o(n^3)$ four-sets on at most seven
vertices and $K_\sigma^Y=o(1)$ for either one sign. Write
$R_0=1+N/n^2$, $v_*=n/R_0$. Use the actual triangles
$$
      \tau=((a,s,t),(r,b,t),(r,s,c))
$$
with all three pairs of $\omega=(a,b,c)$ missing. For $p\in A_b$
put $z=P_b p$, and use
$$
 L=g(a,z),\quad U=g(p,c),\quad W=LU,\quad
 V_{bs}=\{p\in A_b:F(p,s)=H(s,P_b p)=1\}.
$$
The baseline $X_\tau(p)$ reads $f(p,s)$ if $g(p,t)=\sigma$ and
$h(s,z)$ otherwise. All signs are padded by zero off $A_b$.

Let $\mathcal L$ be any list of $\Omega(n^3)$ distinct triangles,
$m(a,b,c)$ its own tip counts and $B$ its number of tips. Assume
$$
                           B=o(n^3/R_0).                           \tag{1}
$$
This property passes to every dense sublist. At $N=O(n^2)$ it holds
for **every** list by [two representation tests §4](two-representation-tests.md).
In particular arbitrary earlier deletions are allowed. The following
statements are uniform in moving sets along the sequence.

* For any $P_b^0\subseteq A_b$ write $x_{bs}=|P_b^0\cap V_{bs}|/n$.
  In occurrence mean positive deficit on $\mathcal L$,
$$
  \boxed{\quad \frac2n\sum_{p\in P_b^0} W_\omega(p)
                 \ \ge\ \frac{8x_{bs}^4}{2+x_{bs}^2} .\quad}        \tag{2}
$$
  If the strips have sizes at least $\delta n$ on the tested
  occurrences, the left side stays positive in probability in
  the iterated lower-tail sense.
* For every fixed $h\ge1$ and arbitrary $D_b\subseteq A_b^h$,
  $$\mathbb E_{\tau\in\mathcal L}
       n^{-h}\sum_{\vec p\in D_b}\prod_{\ell=1}^h W_\omega(p_\ell)$$
  has positive lower limit whenever the same average with product
  one has positive lower limit. There is no product restriction on
  $D_b$. Section 3 gives the graph form, with optional prescriptions
  on the two signs.
* Write $g_h(\vec x,c)=\prod_{\ell=1}^h g(x_\ell,c)$ and use the same
  convention for $(g^\top)_h$. All operators and singular values
  below use uniform probability on each index set. Put
  $B_D(k)=\sum_{i\le k}\sigma_i(D)^2$, always with the original
  denominators even on submatrices. Define
$$
 M=n^{-3}\sum_\omega m(\omega)^2,\qquad
 T(a;(b,c))=m(a,b,c),\qquad \widehat T(c;(b,a))=m(a,b,c).
$$
  For every fixed $\delta>0$ and $h\ge1$ we have
$$
 \boxed{\quad
   \liminf_n\ \min_{\substack{\Lambda\subseteq X^h,\ C\subseteq Z\\
                         |\Lambda|\ge\delta n^h,\ |C|\ge\delta n}}
          B_{1_\Lambda g_h1_C}(\lceil M\rceil)>0 .\quad}             \tag{3}
$$
  This holds also for the transposed version. The rank may be
  replaced by **any** integer $k$ with $\sigma_{k+1}(T)=o(1)$, or
  with $\sigma_{k+1}(\widehat T)=o(1)$. In fact it may be replaced
  by $\lceil\sum_i\sigma_i(T)^q\rceil$ or its analogue for
  $\widehat T$ for each fixed $q>0$. No rank enlargement depending
  on $h$ is needed. The lower bound itself can depend on $h$.
  At quadratic count even the original $M$ is $o(n)$ by
  [ordinary scarcity (3)](ordinary-scarcity.md). For $h=1$ the
  assertion removes the extra moving rank in [local descent (1)](local-descent.md)
  and localizes the rank to an arbitrary dense sublist.

## 2. A signed lower bound on strips

We first verify that the baseline vanishes against all separated
tests at fixed $b$, in averaged cut norm. Use arbitrary signed
weights of modulus at most one. Then
$$
   \sup_{\alpha,\beta}\left|n^{-4}\sum_{\tau,p\in A_b}
         \alpha(\tau)\beta(b,p) J(\tau,p)\right|=o(1)
      \qquad(J=X_\tau,\ L,\ U).                                  \tag{4}
$$
Here and below the outer sum over $\tau$ includes the matching
label $b$. For $L$ fix $b$ and group by $a$. The load at $a$ is
at most $n$, and $p\mapsto z$ is injective. Apply the cut of $g$.
For $U$ group by $c$ instead. For $X_\tau$ expand twice the sign
as $f(p,s)+h(s,z)+\sigma g(p,t)(f(p,s)-h(s,z))$. At fixed $b$
the first two terms use the adjacent cuts since the load at $s$
is at most $n$. For the last term fix $b,s$ and use the cut of $g$
between $p$ and the injectively varying $t$.

By [centre split (3)](centre-split.md) the errors $X_\tau=1,W=-1$
have total mass $o(1)$ in this denominator. Thus with
$J_0=2\,1_{\{W=1,\ X_\tau=-1\}}$ we may replace $W$ by $J_0$ in
(4) in the sense that their difference has vanishing cut norm
there. Importantly, $J_0$ is nonnegative.

On any dense sublist of $\mathcal L$ repeat the two draws of
[two representation tests §§2–5](two-representation-tests.md).
Write $D=\mathbb E x_{bs}$ on this sublist. Discard whole tips
with multiplicity below $\ell\gg R_0$, choosing $\ell/R_0\to\infty$
slowly enough that $\ell B=o(n^3)$. In the first draw keep the
outputs in $V_{bs}\cap P_b^0$ instead of all of $V_{bs}$.
The two outside-input estimates still give $D^2-o(1)$ for each
miss mass since the same inputs are excluded. In the second
draw the set remains known at $(b,s,j)$, where $j$ is the second
representing label. Each of the two opposite predictions costs
at least $D^4/(2+D^2)-o(1)$ in full probe units. More explicitly
these are the disjoint events with the first output retained and
$$
     F(p,j)=0,\ g(p,P_j a)=\sigma,\qquad\text{or}\qquad
     H(j,z)=0,\ g(p,P_j a)=-\sigma.
$$
The sharpened miss bound $v^2/(2+v)$ applies after the same
transport through $b$ as in that proof. They force $X_\tau=1$ and
$X_{\tau'}=-1$. Both draws have the same strip at $b$. Except for
negligible errors these events charge $J_0/2$ on the second draw.
Equation (4) now gives the lower bound in (2) with the left side
averaged and with $x_{bs}$ replaced by $D$. Bin $x_{bs}$ on a
contrary list with a fixed deficit to obtain (2) as stated.

If the strip has size at least $\delta n$, the event that
$x_{bs}$ is arbitrarily small has vanishing probability in the
iterated sense. In fact for any dense set of pairs with this
strip size, the mass on it of $p\in P_b^0,F(p,s)=1$ is positive
by the cut of $F$ at each $b$. Use the position $(p,b)\mapsto z$
with the strip mark and masks on $(p,s),(b,s)$ to insert
$H(s,z)=1$ by [moving glue §3](ramsey/moving-glue.md). The pair
load of the list is at most $n$. This proves the claimed lower
tail. It also proves the following useful implication, with all
quantities normalized by $n^4$. On any weights
$0\le\alpha(\tau),\beta(b,p)\le1$ supported on the list and the
active rows, respectively,
$$
    \liminf\int\alpha\beta>0\quad\Longrightarrow\quad
      \liminf\int\alpha\beta J_0=\liminf\int\alpha\beta W>0.        \tag{5}
$$
For indicators restrict to occurrences with a fixed positive
lower bound on the strip size. General weights follow by taking
small positive levels and using nonnegativity of $J_0$.

## 3. Multiplication and sign prescriptions

At a common $b$ sample $j$ occurrences and $h$ probe rows, with
repetition. Use full normalization $n^{-1-2j-h}$, restricting the
occurrences to the given list at $b$ and the rows to $A_b$. Each
occurrence can be indexed by $(s,t)$. Allow a weight in $[0,1]$
on the entire occurrence tuple and a weight in $[0,1]$ on the
entire probe tuple. Both may also read $b$. Suppose their product
has positive lower mass. Then for **any fixed simple bipartite
graph** between the tuples,
$$
  \liminf\int \text{weight}\prod_{ij\ \mathrm{edges}}
                           W_{\omega_i}(p_j)>0 .                   \tag{6}
$$
This includes the second assertion of §1 with just one occurrence.

First replace all factors by $J_0$ with error $o(1)$ using (4) and
telescoping. At one edge freeze the other indices. Every remaining
factor now belongs to one side of that edge, since no second copy
of the same edge is used. To sum the estimates in $b$, use the
same ambient indices $(s,t)$ and $p$ for the frozen positions
at every $b$, padding by zero. The test on the two unfrozen
vertices is separated and has a fixed bound.

Next insert the nonnegative factors $J_0$ one by one. If the
preceding mass is positive but the new mass tends to zero on a
subsequence, one can freeze the other indices on this subsequence
with old mass bounded below and new mass tending to zero. This
uses only nonnegativity and the fixed bounds. Equation (5) at
the unfrozen edge gives a contradiction. This proves (6).

**Optional patterns.** With the extra hypothesis
$$
      m(\omega)/v_*\longrightarrow0
               \quad\text{in occurrence probability},             \tag{7}
$$
each edge can instead prescribe the pair $(L,U)$ arbitrarily,
also in a graph containing other signed $W$ edges. Condition (7)
holds at quadratic count by ordinary scarcity (3).

To verify this extension first show that $1_{\{W=-1\}}$ has the
positive-mass implication in (5). Use indicator marks as in §2,
retaining a dense sublist with strips of size at least $\delta n$.
Trim original tips with $m>M'=o(v_*)$ losing negligible mass. Draw
a uniform occurrence on the remaining sublist. At $(a,b)$ use
hidden vertex $c$ with the test set
$$
                     p\in P_b^0,\quad g(a,P_b p)=1.
$$
Its mean mass $v$ is at least $\delta/2-o(1)$ by (4). The joint
atoms of $(a,b,c)$ are $O(M'/n^3)$ and the marginal atoms of $c$
are $O(1/n)$. Thus the mean of the square roots of the conditional
double-positive errors is $O(\sqrt{R_0 M'/n})=o(1)$ by
[two representation tests (8)](two-representation-tests.md),
using $n^2$ parameters. The missing mass is at least
$v^2/(2+v)-o(1)$, and each miss has $W=-1$. This suffices for
the implication, including bounded weights by thresholding.

For any $\epsilon,\epsilon'\in\{\pm1\}$, on the active domain
$$
     1_{\{L=\epsilon,U=\epsilon'\}}
        =\tfrac12 1_{\{W=\epsilon\epsilon'\}}
                  +\tfrac14(\epsilon L+\epsilon' U).
$$
The second term is cut-small by (4). The first is a nonnegative
kernel meeting the implication by the preceding estimate for
the minus case and (5) for the plus case. Apply the same two
steps of replacement and insertion. One can also prescribe just
$W$ at a slot. With no requirement of a negative product at any
slot the extra assumption (7) is unnecessary.

## 4. A single rotation and the rank estimate

Fix $\Lambda,C$ as in (3). For a free actual matching $d$ impose
the occurrence restriction
$$
                          a\in A_d,\qquad P_d a\in C .
$$
For each $b$ take the tuple mark
$$
    \vec p\in A_b^h,\quad
    \vec z=P_b^{\otimes h}\vec p\in B_d^h,\qquad
                   T_d^{\otimes h}\vec z\in\Lambda .
$$
Here a matching superscript means componentwise evaluation with
the **same** label. Averaged over $d$, the mass before multiplying
the signs is bounded below. In fact for a fixed $a$ the fraction
of eligible $d$ equals $\mathbb E_c1_C(c)G(a,c)$, which is
$|C|/(2n)+o_{L^1(a)}(1)$ by the cut of $G$. The occurrence load
at $a$ is at most $n^2$. For the probe tuples we have
$$
 \frac{|\Lambda\cap A_d^h|}{n^h}
        =2^{-h}|\Lambda|/n^h+o_{L^1(d)}(1).
$$
Telescope one coordinate of $F$ at a time, freezing the other
rows and using the cut against an arbitrary sign in $d$.
Push the surviving tuples to $B_d^h$ and apply the same proof at
fixed $d$ using the cut of $H$ to intersect with $B_b^h$. This
costs a further factor $2^{-h}$ up to $o_{L^1(d,b)}(1)$, uniformly
in the pushed set. The load at $b$ is at most $n^2$. In particular
the lower mass before signs is at least
$(|\mathcal L|/n^3)\delta^2/2^{2h+1}-o(1)$.

We can choose a sequence of $d$ with the old mass bounded below
and only $o(n^2)$ exceptions to the angular flip at $d$.
Apply (6) to the star with one occurrence and all $h$ probes,
then apply the flip at $d$ on each $(a,z_i)$. A bad pair $a,z_i$
costs at most $n^2 n^{h-1}$ choices of the occurrence and the
other probes. Thus, writing $D=1_\Lambda g_h1_C$, the resulting
positive quantity up to $o(1)$ is
$$
 \begin{split}
 \mathbb E_{a,b,c,\vec z}\ 
      T(a;(b,c))\,D_d(\vec z,a)\,Y(\vec z;b,c),\qquad
 D_d(\vec z,a)&=D(T_d^{\otimes h}\vec z,P_d a),\\
 Y(\vec z;b,c)&=(-1)^h1_{B_b^h}(\vec z)
                             \prod_{i=1}^h g(T_b z_i,c).          \tag{8}
 \end{split}
$$
Undefined arguments are padded by zero. No lower bound on
the fraction of original $c$ in $C$ was assumed. The rotation
sends the *other* endpoint to $C$ and is independent of $b$.

The operator $T$ is a contraction by its two substochastic
marginals, and its squared Hilbert-Schmidt norm is $M$. The
matrix $D_d$ is a restriction of $D$ after separate partial
injections, hence its singular values are no larger. In uniform
probability normalization $\|D_d\|_{\rm HS},\|Y\|_{\rm HS}\le1$.
By Cauchy, (8) is at most $\|D_d T\|_{\rm HS}$. The square is at
most $B_D(\lceil M\rceil)$ since $TT^*$ is a positive contraction
of trace $M$. Equivalently, test the eigenbasis of $D_d^*D_d$
against this contraction and put the weights on the largest
eigenvalues first. For any integer $k\ge0$ one also has
$$
          \|D_d T\|_{\rm HS}^2\le
                        B_D(k)+\sigma_{k+1}(T)^2.                 \tag{9}
$$
For the moment version put $k=\lceil\sum_i\sigma_i(T)^q\rceil$.
The number of singular values above $\epsilon>0$ is at most
$k\epsilon^{-q}$. Hence the bound in (9) with this latter rank
rounded up is at most
$\lceil\epsilon^{-q}\rceil B_D(k)+\epsilon^2$.
First fix $\epsilon$ less than half the positive lower bound in
(8). This proves the claimed assertion at the original $k$.

For $\widehat T$ use the same star with the probe mark
$\vec p\in\Lambda\cap A_b^h$ and occurrence mark $c\in C$ if
this gives sufficient mass. In general we give a two-rotation
argument so this extra assumption is unnecessary. Use fresh
labels $e,d$ sending $c\mapsto T_e c\mapsto P_d T_e c\in C$.
The probe row changes by $p\mapsto P_e p\mapsto T_d P_e p$.
The score is unchanged, with the two signs from the flips
cancelling in each slot. To see the lower mass, choose $d$
first. For a typical $d$, $T_d(C\cap B_d)$ has size
$|C|/2+o(n)$ by the cut of $H$ and its degrees. For such $d$,
averaging over $e$ and applying the cut of $G$ at $c$ gives
a positive fraction of eligible occurrences. For the tuple mark
first restrict $\Lambda$ to $A_d^h$, send it to $B_d^h$, intersect
with $B_e^h$, send back to $A_e^h$ and intersect with $A_b^h$.
Each intersection costs $2^{-h}$ up to negligible absolute mean
error as before. The first flip has $o(n^2)$ errors at typical $e$,
the second has $o(n^2)$ errors at typical $d$, and pulling them
back along the partial injections costs no extra factor.
Now use (8)–(9) with $c$ in place of $a$ and the restricted
matrix $D(T_d^{\otimes h} P_e^{\otimes h}\vec p,P_d T_e c)$.
Interchanging $X,Z$ in the full proof gives the transposed claim.

## 5. Conditional law on a tuple of probes

A more local reading of the product assertion is useful. Fix any
such list. Put $m_b^0=|\mathcal L_b|/n^2$. For a fixed $h$ take
$b$ uniform with $m_b^0\ge\delta$, and uniformly count tuples of
probes in $A_b^h$. Assertions below use the original denominator
$n^{h+1}$, even if this event is sparse. Conditional on $b,\vec p$
use a uniform occurrence from the list at $b$. For $S\subseteq[h]$
write $\chi_S(l)=\prod_{i\in S}l_i$ on sign strings, and put
$$
     C_{SD}(b,\vec p)
        =\mathbb E_{\tau\mid b}\chi_S(L)\chi_D(U).
$$
Then
$$
  \mathbb E_{b,\vec p}1_{\rm tested}\,|C_{SD}|=o(1)\quad(S\ne D),
  \qquad
  \lim_{\eta\downarrow0}\limsup_n
    \Pr_{b,\vec p}(\text{tested},\ \min_S C_{SS}<\eta)=0 .         \tag{10}
$$
In the second assertion take a contrary tuple set as $D_b$ in
the star calculation. Thus the assertion includes tuple sets
chosen after computing the conditional law. For the first assertion
multiply by the sign of the expectation (and the bounded inverse
of $m_b^0$), freeze all but a probe in the symmetric difference,
and use (4) for the corresponding single sign. This proves (10).

Consequently, up to $o(1)$ in mean total variation, the conditional
law equals the following distribution. Sample a uniform sign string
and independently a string of law $W$ at this tuple. Output the
uniform string and its coordinatewise product with the second
string. Indeed the diagonal Walsh coefficients are exactly the
same and the off-diagonal ones of the new law are zero. Under (7),
all $2^h$ point probabilities of the second string stay bounded
away from zero in probability, by the prescription form of §3
on a contrary tuple set.

For almost every tested tuple in the iterated sense, the matrix
$C$ therefore has bounded inverse, even without (7). Explicitly,
given any tolerated fraction, take the lower threshold in (10)
small enough, then bound the norm of the off-diagonal part by half
that threshold outside the exceptional fraction. In particular
one can prescribe the $2^h$ integrals of a function of $L$ against
the $2^h$ indicators of the strings of $U$, with bounded coefficients
for bounded data. Use the Walsh bases and invert $C$. The solution
may be signed. This does not impose any of the internal signs at
the same slots.

## 6. Moment and deletion formulations

Let $r_{\delta,h}(s)$ be the minimum at rank $s$ on the left of
(3), taking the smaller of the two orientations. Under (1),
for every fixed $q>0$ the two sums of $q$-th singular powers of
$T,\widehat T$ diverge. Indeed the normalized operator norm of
$g_h$ tends to zero. Its column Gram has entries
$\langle g_c,g_{c'}\rangle^h$, in kernel units. Its squared
Hilbert-Schmidt norm is at most that of the corresponding Gram
at degree one, which tends to zero by the cut of $g$. Apply (3).
In fact if $r_{\delta,h}(s_n)\to0$ at any sequence of positive
integer ranks, then
$$
 \frac1{s_n}\min\left(\sum_i\sigma_i(T)^q,
                     \sum_i\sigma_i(\widehat T)^q\right)
                      \ \longrightarrow\ \infty .                \tag{11}
$$
The reason is $r_{\delta,h}(C s)\le\lceil C\rceil r_{\delta,h}(s)$
for fixed $C\ge1$ by singular value ordering. An equivalent useful
comparison from (9) is that each of $T,\widehat T$ must have more
than $C s_n$ singular values above some fixed positive threshold,
for every fixed $C$ and large $n$. The threshold can be kept
independent of $C$ by choosing a uniform lower bound on (8) by a
minimizing subsequence and using (9) at $\lceil C s_n\rceil$.
The statement at $q=2l$ counts actual $2l$-step closed walks of
tips, with multiplicities. Specifically $\operatorname{tr}(TT^*)^l$
is their count divided by $n^{3l}$ for alternating vertices
$a,(b,c)$, with repetitions allowed.

In particular, at $N=O(n^2)$, for arbitrary surviving lists
and with $m$ the **surviving** multiplicity,
$$
  \lim_{\eta\downarrow0}\limsup_n\sup_{\rm lists}
     n^{-3}\#\{\tau\text{ surviving}:
                       r_{\delta,h}(m(\omega))\le\eta\}=0 .        \tag{12}
$$
If this failed, select the offending dense list at a vanishing
threshold, and let $s_n$ be its maximum multiplicity. By
monotonicity $r_{\delta,h}(s_n)=o(1)$, yet on this list
$\|T\|_{\rm HS}^2\le s_n$. This contradicts (11). The
minimizing sets in (12) can even depend on the occurrence.
For $N=o(n^3)$ the same holds on the part where
$m/R_0\to\infty$ in the sense of first restricting to $m\ge LR_0$
and then taking $L\to\infty$. A contrary diagonal list has (1).

Thus at quadratic count, if one fixed tensor degree has a moving
positive-area restriction with vanishing squared head at rank
$n^\alpha$, then under either vanishing sign all but negligible
original mass after any deletion has remaining multiplicity
greater than $C n^\alpha$ for every fixed $C$. This criterion
does not require decay of the unrestricted degree-one head.
It does not prove that a suitable restriction or degree exists.

## 7. Returns without a multiplicity restriction

In this section drop **both** (1) and (7). Keep the one vanishing
sign and $N=o(n^3)$. For any fixed $l$ and any $2l$ triangle lists
use the probability kernels $T_i$ of §1, even allowing different
lists at different steps. Write
$$
      P=T_1 T_2^*\cdots T_{2l-1}T_{2l}^* .
$$
For each fixed $C$,
$$
       \boxed{\quad \mathbb E_{a,a'} P(a,a')1_{\{P(a,a')\le C\}}
                         =o(1).\quad}                             \tag{13}
$$
This is a statement on actual endpoint mass. It applies also with
the hatted operators. One may thin arbitrarily on whole paths and
measure the density using only the retained paths. The translation
between probability kernels and ordinary matrices matters here.
In the unthinned case $P(a,a')$ is the number of paths from $a$
to $a'$ divided by $n^{3l-1}$.

This extends the argument of [sparse walks §§1–2](ramsey/sparse-walks.md)
to either single vanishing centre statistic. We give the additional
step, which only needs the sure comparison on $11$. In a two-edge
step take three independent letters $(b,s,j)$ and the partial
injection from $a$ to $a'$ through a common $(b,c)$,
$$
   a\mapsto c=P_s T_b P_s a,\qquad
   c\mapsto a'=T_j P_b T_j c .
$$
At a fresh symbol $z$ take the mask
$$
       z\in B_b,\qquad p=T_b z\in V_{bs}\cap V_{bj}.
$$
The two tests of §2 on this mask give $g(a,z)=g(p,c)=g(a',z)$
up to negligible errors. At fixed letters the maps through the
path are partial injections. In particular every occurrence error
with its probe has at most $n^{3l-2}$ choices of the other letters
and then at most one starting row. Thus its charge is valid in
the original denominator $n^{3l+2}$, even before thinning.
Use the intersection of these masks over all steps.

The mask has size bounded below in probability in the iterated
sense over the words. To check a step starting with any given
strip of size at least $\delta n$ in $Z$, first intersect with
$B_b$ and pull back by $T_b$. By the cut of $H$ one has size
at least $\delta n/3$ outside negligible mass of $b$. Now
apply the strip assertion for $V$ in §2 twice, first at $s$,
then at $j$, using the result after $s$ as a strip depending on
$b$. The second application is uniform over the frozen $s$,
since the strip there can be chosen arbitrarily for each $b$.
More precisely, given a loss tolerance, first choose a positive
threshold for the first intersection and discard failing $b,s$.
Fill unused strips arbitrarily at adequate-size matchings before
the second step. Then choose a possibly much smaller fixed
threshold for that step. This argument iterates over independent
blocks of letters, since the incoming strip is fixed by the
earlier letters. Independence of the bits at a row has not
been assumed.

Finally retain only light endpoints. In [moving glue §4](ramsey/moving-glue.md)
use the independent inputs $a$ and the whole word, with output
$a'$ on the retained positions. The output atoms given $a$ are
at most $C/n$ by lightness and given the word at most $1/n$
by injectivity, without conditioning on survival. On a positive
retained mass, the mask on word and $z$ still has positive mass.
Split by $g(a,z)$ on the first input. Both values of the last
sign must occur on positive mass on at least one such positive
piece, contradicting the comparison. This proves (13).

For one dense list the total path mass is at least
$(|\mathcal L|/n^3)^{2l}$ by Jensen for $TT^*$ on the constant
and the two-step Cauchy bound. Thus (13) also gives divergence
of all fixed positive singular moments without (1), by squaring
the density on its heavy part and using
$\mathbb E P^2=\sum_i\sigma_i(T)^{4l}$. No polynomial rate or
near-equality of the endpoint sign vectors on **all** symbols
is concluded by this argument.

## 8. Checks and continuations

[DATA] [Local test](code/check_codex_strip_products.py) on 53 partial
boards with retained occurrences gave 3,710 baseline entries, 11,022
four-edge walks, 9,221 common walk probes, 21,299 rotated products
and 5,816 Walsh entries. The counts keep the actual angular errors.
The 2,430 small spectral inequalities use numerical Jacobi estimates,
separate from the integer tests. This is diagnostic only.

[Labelled path tests](labelled-path-tests.md) keeps the nonvarying
letters in (13) and permits additional identifications.
[Return responses](return-responses.md) gives one common space
independent of the degree and the further marks.
