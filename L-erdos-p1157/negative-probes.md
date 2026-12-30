# Choosing the reversal at a negative comparison

[PROOF, provisional hand proof] The positive direction of a fresh
test is particularly useful on a list of labels in one tip. Its
error from double positives can be bounded *without* a marginal
density hypothesis on the selected labels. This also applies far
below a fixed fraction of a fibre.

## 1. Setup

Use a partial Latin square on $X,Y,Z$ of order $n$ at density
$1/2+o(1)$, with $N=o(n^3)$ four-sets on at most seven points and
$R_0=1+N/n^2$. Use the three half-density cuts and angle flips
of [half cap §7](half-cap.md). Here a cut error $o(1)$ uses
probability normalization. Write $F,G,H$ for the three shadows on
$XY,XZ,YZ$, $g=2G-1$ and $P_b:A_b\to B_b$ for the matching at
$b\in Y$ with inverse $T_b$.

Use any list of distinct triangles
$$
       \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad
       F(a,b)=G(a,c)=H(b,c)=0 .
$$
The tip $\omega=(a,b,c)$ has $m_\omega$ surviving representations.
Each is determined by $s$ given $\omega$. Use full occurrence units
$n^{-3}$, hence tip weights $m_\omega/n^3$. For $p\in A_b$ use
$$
 \begin{split}
 z&=P_b p,\quad L=g(a,z),\quad U=g(p,c),\quad W=LU,\\
 I_s&=F(p,s),\quad J_s=H(s,z),\quad V_s=g(p,t).
 \end{split}
$$
In §§3–5 assume $K_\sigma^Y=o(1)$ for either one fixed sign in
[centre split §1](centre-split.md). At quadratic count $N=O(n^2)$
this gives $m_\omega/R_0\to\infty$ in original occurrence measure
on every such list by [two representation tests §4](two-representation-tests.md).
This means the mass of $m_\omega\le C R_0$ tends to zero for
each fixed $C$. At subcubic count one can work just on tails
$m_\omega\ge D_n R_0$ with $D_n\to\infty$.

## 2. A uniform positive test at small multiplicity

There is a set of $n-o(n)$ good labels with the following
property, independently of any list or marks. For any probability
$\mu$ on the good labels with maximum atom at most $1/l$, and
any row set $S$ of size $dn$, put $w=\mathbb E_{s\sim\mu}
n^{-1}\sum_{p\in S}F(p,s)$. Uniformly for $l/R_0\to\infty$,
$$
                  w\ge \chi(d)-o(1),\qquad
                      \chi(d)=\frac{d^2}{4+d}.                    \tag{1}
$$
The same labels work for $H$ and arbitrary symbol sets.
In particular for each fixed $\delta>0$ there is a constant
$C_\delta$ such that $l\ge C_\delta R_0$, $d\ge\delta$ imply
$w\ge\chi(\delta)/2$ for all large orders. This follows by
diagonalization, with no explicit rate of cut convergence.

Here are the changes to [both equal types §2](both-equal-types.md).
For the $F$ test take good $s$ with degree $(1/2+o(1))n$ in $H$,
with $o(n^2)$ failures of the angular flip at a symbol $y$ on
a pair of incident labels $s,j$, and with
$$
      \mathbb E_p\left|\mathbb E_y H(s,y)G(p,y)-1/4\right|=o(1).
$$
All tolerances may tend to zero uniformly on $n-o(n)$ labels
by averaging and the cuts. Intersect with the dual good set.
These are the only exceptions we remove.

Take fresh uniform $y$ and write $T^y j$ for the row of the cell
with label $j$ and symbol $y$. Push $\mu$ through $T^y$ where
defined, in subprobability units. Let $b_y$ be its mass, $u_y$
the density of the pulled test $\{j:T^y j\in S\}$ in the label
part, and $a_y$ the positive incidence mass of the pushed law
on this test, using all $n$ possible test labels as denominator.
By the choice of good labels and the $G$ cut, uniformly in $S,\mu$,
$$
       \mathbb E b_y=1/2+o(1),\qquad
       \mathbb E b_y u_y=d/4+o(1),\qquad
       \mathbb E a_y=(d-w)/4+o(1).
$$
For the middle identity $u_y=n^{-1}\sum_{p\in S}G(p,y)$ is
$d/2+o(1)$ in absolute mean. The last identity flips the tested
entry to $1-F(T^y j,s)$ before averaging $y$.

The crucial estimate uses the pushed law $\mu_y$. It satisfies
$$
       \max_i\mu_y(i)\le 1/l,\qquad
       \max_i\mathbb E_y\mu_y(i)\le 1/n
$$
by injectivity in $s$ at fixed $y$ and in $y$ at fixed $s$.
Thus for the double-positive error $e(i,i')$ of
[two representation tests §3](two-representation-tests.md),
including repetitions,
$$
  \mathbb E_y e_y=\mathbb E_y\sum_{i,i'}\mu_y(i)\mu_y(i')e(i,i')
       \le \frac{1}{nl}\sum_{i,i'}e(i,i')\le\frac{12R_0}{l}.
$$
At $b_y\ge\eta>0$ the two-draw estimate gives
$$
  a_y^2/b_y+2a_y^2/(b_y u_y)\le 2a_y+e_y/b_y .
$$
The second quotient is zero on an empty test. Both main left
terms together are at most $3b_y$ on discarded $y$ since
$a_y\le b_y u_y$. Cauchy with the two denominators, followed
by $\eta\downarrow0$, gives
$(d-w)^2/8+(d-w)^2/(2d)\le(d-w)/2$ on limits with $d>0$.
This proves (1).

Equivalently, on *any* $S$ of density at least $\delta$ all but
$O_\delta(R_0)$ good labels meet $S$ on at least
$\chi(\delta)n/2$ positive positions. Apply the result to the
uniform distribution on the exceptions. The exceptional labels
may depend on $S$. This conclusion only uses one shadow at a time.

## 3. Two exact alternatives

Assume now $K_\sigma^Y=o(1)$. Delete $o(n^3)$ occurrences once
so that on **each** remaining occurrence there are $o(n)$ bad
probes in total, and the representing label is good. The bad
probes are failures of any of the following implications, with
each crossed test required only in its domain,
$$
 \begin{aligned}
  g(r,z)&=-V_s,\\
  I_s=1&\ \Longrightarrow\ g(r,P_s p)=-U,\\
  J_s=1&\ \Longrightarrow\ g(T_s z,t)=-L,\\
  W=-1&\ \Longrightarrow\
       (V_s=\sigma\ \Longrightarrow I_s=0),\
       (V_s=-\sigma\ \Longrightarrow J_s=0).
 \end{aligned}                                                    \tag{2}
$$
The first three lines are angle flips. A failure at $b$ leaves
at most $n$ choices of $s$. At $s$ the first of its two flips
leaves $b$ to choose, and the second also leaves at most $n$
choices of $b$. The last line uses both equalities in centre
split (3) and the first flip. The total is $o(n^4)$, and each
bad label has at most $n^2$ occurrences.

Use probes with $W=-1$. On the good positions the following
two requests impose all the indicated data.
$$
\begin{array}{c|c|c|c|c}
\text{request}& (I_s,J_s,V_s)&\text{centre}&
 \text{centre sign}&\text{two crossed signs}\\ \hline
 I_s=1 &(1,0,-\sigma)&(p,t)&-\sigma&(L,L)\\
 J_s=1 &(0,1,\sigma)&(r,z)&-\sigma&(-L,-L)
\end{array}                                                       \tag{3}
$$
For the first line the crossed tests are $g(T_b t,P_s p)$ and
$g(T_s t,P_b p)$. For the second they are $g(T_b z,P_s r)$
and $g(T_s z,P_b r)$. Call two positive crosses an actual
reversal and two negative crosses its complemented test. Thus
one can select either, with the choice of arm read from $L$.
The two tests in a column use different centres. The
complemented test makes no assertion of two additional edges.

For any set $S_\omega\subseteq\{p\in A_b:W=-1\}$ with
$d=|S_\omega|/n$, and any subset of the pruned representatives
of size $l$ with $l/R_0\to\infty$, **each** line of (3) occurs
on at least $\chi(d)-o(1)$ of the representative–probe pairs
in full probe units. This is uniform in the tip and in the two
sets, by (1) on $S_\omega$ or on $P_b S_\omega$ followed by
(2). For $d\ge\delta$ the lower bound may be replaced by
$\chi(\delta)/3$ already at $l\ge C_\delta R_0$.
Consequently all but $O_\delta(R_0)$ pruned representatives
at the tip have both lines on at least $\chi(\delta)n/3$
positions each of that set. Alternatively, to request an
actual reversal throughout the set when $L$ varies, split
by $L$ and use the larger piece with density at least $d/2$.

## 4. General finite patterns within a single tip

Take $m$ pruned representations at one tip with $m/R_0\to\infty$.
Draw a fixed number $k$ of them independently and uniformly,
and independently draw $h$ uniform probe rows. Allow a joint
mark on all $k$ representations and a joint mark on the probes
restricted to $W=-1$ in each column. Both marks may read the
tip. If their product has positive lower mass, every prescribed
$k$ by $h$ array of the two lines in (3) has positive lower mass.
The same is true for prescribed actual or complemented tests.
One may keep a fixed pattern of $L$ signs on the columns if
already included in the initial positive mass.

Indeed, insert requests one at a time. At each slot, freeze all
other representatives and all other probes. Earlier restrictions
separate across the two remaining indices. A failure would select
values of the frozen indices with previous mass bounded below
and new mass tending to zero. This contradicts §3 after thresholding
the two bounded weights. Coincidences of the drawn indices cost
$o(1)$. The proof permits the initial marks to depend on the
order and imposes no product condition within either tuple.

In particular for all but an arbitrarily small fraction of probe
tuples in original probe units, within a prescribed joint probe
mark, every row pattern has a positive fraction of the pruned
representatives. The fraction may depend on the tolerated loss.
Otherwise use the offending tuples as the probe mark and pass
to one fixed row pattern.

## 5. Supplying the negative probes

At $N=O(n^2)$, for an arbitrary strip $S_b\subseteq A_b$ of
density $d_b$, the two sets in $S_b$ with $W=-1$ and specified
$L=\pm1$ each have size at least
$$
                  n\,\frac{d_b^2}{2(4+d_b)}-o(n)                  \tag{4}
$$
in occurrence mean deficit. Indeed [outer strip tests (2)](outer-strip-tests.md)
or [labelled path tests (10)](labelled-path-tests.md) gives
the sum, and the difference is the strip sum of $(L-U)/2$,
negligible by the cuts. For a varying density use fixed bins
then continuity. The occurrence mass of tips losing even half
their rows in the pruning is negligible. Thus §4 applies in the
original measure on any strip of size at least $\delta n$,
with either prescription for $L$ in each column.

In particular take $S_b=A_b$. Both classes in (4) have density
at least $1/36$ up to vanishing mean deficit. On each class
each of the two lines of (3) occurs at least
$\chi(1/36)n=n/5220$ times up to vanishing mean deficit on
individual occurrences. To see the individual statement apply
§3 to any fixed-deficit subset of the pruned rows at each tip.
Such a subset has size $O(R_0)$ by (1) and diagonalization.
The total mass of these exceptions vanishes since the number
of tips is $o(n^3/R_0)$.

This strengthens the single-slot count in the presence of a
vanishing centre sign. The lifting in §4 is inside a
possibly very thin fibre. [Outer strip tests §§3–4](outer-strip-tests.md)
gives unconditional fixed arrays in a different sampling law,
at a shared hole with independently varying outer symbols.
None of these results prescribes a sign for a centre fixed
before the choice of arm in (3).

## 6. A second flip and both signs without a marginal condition

In §2 one can choose the good sets on all three parts at once
and work with any two distinct parts. On the very same good
labels, for a test on either other part, the missing mass satisfies
$$
          d-w\ge\chi_2(d)-o(1),\qquad \chi_2(d)=\frac{d^2}{8+d}    \tag{5}
$$
uniformly for $l/R_0\to\infty$. This trades some constant for
removal of the marginal condition. In particular for every fixed
$d_0>0$ and all sufficiently large $n$, on **every** test set
of density at least $d_0$ all but $O_{d_0}(R_0)$ good labels give
at least $\chi_2(d_0)n/2$ positions of each sign separately.

Indeed take the first push in §2 and apply (1) on the opposite
part to its normalized law. First discard pushed mass on bad
vertices. Its expectation is $o(1)$ by the second pushed atom
bound, regardless of $\mu$. If $b'_y$ is the remaining mass,
on $b'_y\ge\eta$ the new atom cap is $1/(\eta l)$ or smaller.
Consequently
$$
      (d-w)/4+o(1)=\mathbb E a_y\ge
             \mathbb E b'_y\chi(u_y)-\eta-o_\eta(1).
$$
Use $u_y=d/2+o_{L^1}(1)$, $\mathbb E b'_y=1/2+o(1)$
and let $\eta$ decrease. This gives
$2\chi(d/2)=\chi_2(d)$. Apply diagonalization and the uniform
law of the exceptional labels for the last assertion of the
preceding paragraph. The common set of good vertices is chosen
before $d_0$. No iteration at a growing number of steps is used.

A useful operator formulation concerns **all** submatrices of
the original shadow, even at unbounded $R_0$. If one side is
a subset of good vertices of size $\gg R_0$ in the sense that
its ratio to $R_0$ diverges, and the other has fixed positive
density, both colours have density bounded below. For instance
for every fixed $d_0>0$, no constant rectangle of the pruned
shadow with a side of size $d_0 n$ can have more than
$O_{d_0}(R_0)$ vertices on the other side. The statement extends
to sign prescriptions on a fixed number of independent probes
against one such vertex, by applying the two signs to each
remaining subset. It does not assert half densities in these
thin rectangles.

## 7. A conditional bound at pairs of labels

At quadratic count with either $K_\sigma^Y=o(1)$ we get
$$
     \mathbb E_{b,s}
          \big(1/20880-K_{-\sigma}(b,s)\big)_+=o(1),             \tag{6}
$$
where $K_{-\sigma}(b,s)$ uses the two **fixed** labels in the
definition of centre split §1 and denominator $n^2$ on the
row and symbol. Use all triangles in §5. For almost every pair
of labels there are $n/4+o(n)$ common symbols by the $H$ cut.
Outside $o(n^3)$ triples, at each such symbol $t$ exactly one
of the two orders of $b,s$ gives a triangle with missing outer
pairs. The angle at $t$ selects the order, then the two other
angles give the two remaining holes. A bad angle in any of
these orientations specifies the three actual cells, with
bounded order multiplicity. For that triangle take $L=1$ and
the first line of (3). These actual reversals are counted at
$(p,t)$ in either order of the labels. Distinct common symbols
give disjoint tests, and the full mean deficit in §5 summed
over their triangles costs $o(n^4)$. This proves (6).
The zero-sign hypothesis is global. The smaller unsigned bound
in [outer strip tests §2](outer-strip-tests.md) has no such
hypothesis.

## 8. Finite accounting

[Checks](code/check_codex_negative_probes.py) include the
averaged pushed-atom estimate, the flip cost with actual failure
terms, the two centre identities and the two ordered-pair keys.
For integer weights of sum $M$, after a push write $m$ for
surviving weight, $d$ for test cardinality, $S$ for the
positive weighted incidence count and $E$ for the weighted
sum of common-input double positives in counts. The finite
inequality is $(d+2n)S^2\le2dnmS+dnE$. The first test draft
omitted $n$ on the error term, caught by a finite failure and
corrected. The probability inequality in §2 includes the
normalization of the pivot in $e_y$ throughout.
