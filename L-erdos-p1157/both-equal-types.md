# Using both constant predictions in the two-representation test

[PROOF, provisional hand proof] The first prediction may be fixed
by $00$ as well as by $11$. A fresh flip treats the additional
case. The two classes of probes must be pooled **before** the
second comparison. We keep the original hypotheses and normalization
of [two representation tests §§1–5](two-representation-tests.md).
In particular $|E|/n^2\to1/2$ and $N=o(n^3)$.

## 1. Statement

Let $\mathcal L$ be any list of $\Omega(n^3)$ distinct triangles
with missing outer pairs and $B=o(n^3/R_0)$ distinct tips, with
$R_0=1+N/n^2$. No vanishing centre assumption is imposed for
the first estimate. Take any $S_b\subseteq A_b$. For a uniform
occurrence $\tau$ on the list and an independent uniform row $p$,
put $z=P_b p$ on the strip. Use the bits
$I_s=F(p,s),J_s=H(s,z)$, the prediction $X_\tau=f(p,s)$ if
$g(p,t)=\sigma$ and $h(s,z)$ otherwise, and the target
$W=g(p,c)g(a,z)$. Write
$$
 \begin{split}
 x_{bs}&=n^{-1}\#\{p\in S_b:I_s=J_s=1\},\qquad D=\mathbb E_\tau x_{bs},\\
 \epsilon&=\Pr(p\in S_b,\ X_\tau\ne W),\\
 a(x)&=x^2+\frac{x^2}{4+x},\qquad
 \varphi(v)=\frac{v^2}{2+v}.
 \end{split}
$$
Then for either fixed $\sigma$,
$$
                  \epsilon\ge 2\varphi(a(D))-o(1).                \tag{1}
$$
If $K_\sigma^Y=o(1)$ the following therefore holds up to vanishing
mean positive deficit in the original occurrence denominator,
uniformly over the strips:
$$
       \boxed{\quad \frac2n\sum_{p\in S_b} W_\omega(p)
                      \ \ge\ 8\varphi(a(x_{bs})).\quad}            \tag{2}
$$
Indeed $X$ has negligible signed integral in strip absolute mean
by [strip products (4)](strip-products.md) and $X=1,W=-1$ costs
$o(1)$ by [centre split (3)](centre-split.md). Thus four times
the prediction error gives the mean left side. On a contrary
dense sublist bin $x_{bs}$ to fixed small tolerance, using the
continuity of the right side. The tip hypothesis passes to that
sublist.

## 2. A positive incidence on a moving set

We include the sharpening of the negative-side estimate of
[probe gains §2](ramsey/probe-gains.md) used below. Let a
parameter $h$ carry a conditional probability on a vertex $i$
with maximum atom $1/l$, where $l/R_0\to\infty$, and unconditional
atoms $O(1/n)$. Let $U_h$ be a set in another part. Let $d$ be
its mean size divided by $n$ and $w$ the mean mass of occupied
tests on it with full test denominator. Then
$$
                              w\ge d^2/(4+d)-o(1).                 \tag{3}
$$

To see this take a fresh independent matching $y$ in the third
part, mapping the hidden part into the probe part. Push the
conditional law forward on its domain, without normalizing, and
pull $U_h$ back on its image. Write $b$ for the resulting law mass,
$u$ for the pulled size divided by $n$ and $a'$ for the positive
test integral of this law on that set. Undefined positions give
zero. Then
$$
    \mathbb E b=1/2+o(1),\qquad
    \mathbb E bu=d/4+o(1),\qquad
    \mathbb E a'=(d-w)/4+o(1).
$$
The first two use degrees and the image cut uniformly on each
$U_h$. For the third, on eligible pairs the flip replaces a
positive by an original negative up to negligible errors. At a
uniform independent probe and the original marginal of $i$, the
eligible proportion of $y$ is $1/4+o_{L^1}(1)$ by the two cuts.
That absolute mean error allows restoring the mark on $h$ and the
probe.

For $b\ge\eta>0$ the two-draw common-input estimate for the pushed
law gives
$$
       (a')^2/b\le 2\big(a'-(a')^2/(bu)\big)+e_{h,y}/b .
$$
Here $e_{h,y}$ is the integral of the double-positive error over
two independent pushed draws in subprobability units, including
the diagonal. Each missing opposite output costs at most
$\int\theta(b-\theta)$ before division by $b$, where $\theta$
is the pushed occupancy mass on the pulled set. Apply Cauchy
there, interpreting zero denominators as zero. The unconditional
pushed atoms are at most $1/n$ since each fixed original vertex
hits a given output at most once as $y$ varies. The conditional
cap remains $1/l$, hence $\mathbb E e_{h,y}=O(R_0/l)$. Average
the inequality and send $\eta$ to zero after the order limit.
The omitted main terms cost $O(\eta)$ since $a'\le bu$. Applying
weighted Cauchy to **both** squares yields on limits with $d>0$
$$
           (d-w)^2/8
                 \le 2\left((d-w)/4-(d-w)^2/(4d)\right).
$$
Cancel $d-w$ if positive to obtain (3). The cases $w=d$ and
$d=0$ are immediate.

## 3. Accounting on one unordered pair of representations

Use the ordered two-draw law of two representation tests §2, with
labels $s,j$ and internal symbols $t,u$. Trim whole tips below
$l\gg R_0$ sufficiently slowly that $lB=o(n^3)$. This has
negligible cost. All masses below include $p\in S_b$ in full
probe units. Both constant types $11,00$ at the first draw have
mass $D+o(1)$ since their difference is $I_s+J_s-1$ and the
linear terms vanish by the two adjacent cuts. The same applies
to the second draw. In particular $0\le D\le1/4+o(1)$ by the
degree of $b$ in occurrence mean.

For $i=1,2$ let $A_i$ be the mass with first type $11$ and the
$i$th bit of the second zero. Let $C_i$ be the mass with first
type $00$ and the $i$th bit of the second one. Then
$$
               A_i\ge D^2-o(1),\qquad C_i\ge D^2/(4+D)-o(1).
$$
The first estimate is the outside input restriction of
[two representation tests (12)](two-representation-tests.md),
retaining only the outputs on the strip. The second uses (3)
with parameter $(\omega,s)$ and hidden $j$. For $i=2$ transport
the $00$ probe set by $P_b$.

Put $c_0=\Pr(11,00)$, with the types given in draw order and the
strip retained. Exchangeability gives $\Pr(00,11)=c_0$. For
each $i$ pool the two events defining $A_i,C_i$, **requiring the
second type to be mixed**. The resulting probe mask depends only
on $b,s,j$ and has mean size
$$
              v_i=A_i+C_i-2c_0\ge a(D)-2c_0-o(1).                \tag{4}
$$
On this whole mask ask for $g(p,u)=\sigma$ for $i=1$ and
$g(p,u)=-\sigma$ for $i=2$. This gives opposite predictions,
with the second draw reading the specified bit. Each demand has
mass at least $\varphi(v_i)-o(1)$ by the second test of
[two representation tests §5](two-representation-tests.md).
In detail use the hidden $u$ for a negative target, or $T_b u$
against $P_b p$ for a positive target. The aggregate error prior
to squaring has square at most $12R_0/(d_0^2 l)$ at retained list
density $d_0$, since $(b,s,j,u)$ determines the pair. The sets
in (4) are fixed at this conditioning.

The two successes are disjoint, and both are disjoint from
$(11,00)$. On successes starting at $00$, switch the order of
the draws. Now the first prediction is positive and the second
negative in all three counts. The switched successes end at $00$
and start at a mixed type, so **no overlap is introduced**.
The common target $W$ disagrees with at least one of the two.
The ordered event $X_\tau=1,X_{\tau'}=-1$ costs at most
$\epsilon$, since its two error directions are charged to the
corresponding equal marginals. It follows that
$$
        \epsilon\ge c_0+2\varphi((a(D)-2c_0)_+)-o(1)
                              \ge 2\varphi(a(D))-o(1).
$$
For the last inequality, $a(1/4)<1/10$ and
$\varphi'(v)=1-4/(2+v)^2<1/4$ on $[0,1/10]$. This proves (1).

## 4. Consequences

On the entire triangle law with the full strip, $D\ge1/8-o(1)$.
Here $a(1/8)=41/2112$. The full-error identity of two representation
tests §5 is $\epsilon=2Q_*+32K_\sigma^Y+o(1)$ in our normalization.
Thus under $B=o(n^3/R_0)$,
$$
     \boxed{\quad Q_*+16K_\sigma^Y
                 \ge 1681/9007680-o(1) > 1/5359-o(1).\quad}      \tag{5}
$$
At $N=O(n^2)$ a single vanishing sign gives the required tip
bound by moving glue as in two representation tests §4. Hence
$\limsup Q_*<1681/9007680$ suffices for positive lower limits of
both centre signs in that regime. If either sign vanishes then
the full mean $Q_\omega$ is at least $1681/1125960-o(1)>1/670-o(1)$.
At $d_{bs}\ge0$ one has the same lower bound in occurrence mean
positive deficit by (2). The bound is conditional and does not
prove that the full score is small.

## 5. Retaining the conditional square

The argument for (1) actually lower bounds the mass of
$X_\tau=1,X_{\tau'}=-1$. Given $\omega,p$ let $e$ be the
conditional error probability of a fresh prediction against
$W$. Conditional independence gives the sharper inequality
$$
          2\varphi(a(D))\le\epsilon-\mathbb E 1_{S_b}e^2+o(1).
$$
Here $\epsilon=\mathbb E 1_{S_b}e$. Under $K_\sigma^Y=o(1)$
the errors at $W=-1$ have negligible mass. Write
$r=\mathbb E|S_b|/n$. The mass of $W=1$ on the strip is
$r/2+\epsilon+o(1)$ since the prediction is balanced there.
By Cauchy, passing to limits,
$$
        2\varphi(a(D))\le
        \epsilon-\frac{\epsilon^2}{1/4+\epsilon}
                    =\frac{\epsilon}{1+4\epsilon} .
$$
We used $r\le1/2+o(1)$. Localize as before to obtain (2) with
the improved right-hand side
$$
           \frac{8\varphi(a(x_{bs}))}{1-8\varphi(a(x_{bs}))}.      \tag{6}
$$
In particular at quadratic count
$$
 \boxed{\quad \limsup Q_*<1681/8994232\quad\Longrightarrow\quad
            \liminf \min(K_+^Y,K_-^Y)>0 .\quad}                  \tag{7}
$$
Indeed $Q_*$ is bounded below by the displayed threshold up to
$o(1)$ on a subsequence with a fixed vanishing sign. The full
occurrence mean is then at least $1681/1124279-o(1)>1/669-o(1)$.

## 6. Finite tests

[DATA] [Checks](code/check_codex_both_equal_types.py) retain the
actual errors on 92 partial boards. They include 88,644 pushes,
123,260 two-draw inequalities, 6,036 direct $11,00$ charges,
15,021 direct mixed charges and 2,235 mixed charges with the
order switched. All comparisons use the same test row across
the two draws. The script also checks the scalar prices over
the rationals. It does not certify the limiting hypotheses.
