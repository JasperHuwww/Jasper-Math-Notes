# A single marked colour at the half-density borderline

[PROOF, local draft, with a finite integer certificate in §5] This builds on [half-cap.md](half-cap.md) and [ramsey-switch.md](ramsey-switch.md). The host in this note is a **full** Latin square, and only the red subset is required to have few configurations. A half-dense partial Latin square need not have an order-preserving completion, so this assumption matters. All mixing conditions below are additional hypotheses.

## 1. An integer inequality for a marked subset of any density

Use the notation of [the three adjacent boxes](ramsey-switch.md). Colour the marked cells $+1$ (red) and all others $-1$. Put
$$
I=\#\{+\text{ signs among }a,b,c\},\qquad K=\#\{+\text{ signs among }A,B,C\}.
$$
Let $M_i$ be the probability of four **red** signs in the box at pivot $i$, and put $p_3=\Pr(I=3)$. With sums over the three parts, we have
$$
24\sum_i M_i\ \ge\ 24 p_3-3+\sum_i (\ell_i+r_i-d_i).
\tag{1}
$$
In fact the two sign sums have equal expectation, since each input and opposite cell is uniform. Their second moments are $3+2\sum_i\ell_i$ and $3+2\sum_i d_i$. Their mixed moment is $\sum_i r_i+2\sum_i\ell_i$. For example, given $y,z$, edge $a$ is fixed, and each of $B,C$ averages to the line mean at $x'$ as $x$ varies. This gives $\mathbb E aB=\mathbb E aC=\ell_X$. Therefore
$$
\mathbb E[(K-I)(K-I-1)]=\frac{3+\sum_i(d_i-r_i-\ell_i)}2.
$$
The integrand is nonnegative by integrality, and equals twelve when $I=3,K=0$. The event $I=3,K>0$ has probability at most $\sum_i M_i$. This proves (1).

## 2. Equality under a spectral assumption

Suppose along a sequence that the red density tends to one half and there are $o(n^3)$ red configurations. Work with subsequential limits of all the bounded moments below, suppressing the notation for limits. We make the following additional assumption in **each** orientation:
$$
r_i\ge0,\qquad d_i\le0 . \tag{2}
$$
Only the limiting inequalities are needed. Sufficient host assumptions are lower spectral bounds $-o(1)$ for the three one-cell operators, and upper spectral bounds $o(1)$ off constants for the symmetric line operators in (4) of the Ramsey note on all but $o(n)$ lines. Line biases have vanishing mean square by the half cap.

All three projections have cut distance $o(n^2)$ from one half in occupancy. Consequently $a,b,c$ are independent fair signs in the limit, by ordinary triangle counting on the three projections. Also $(A,b,c)$ are independent fair signs by the involution at $x$, and similarly at the other pivots. We have $\ell_i=0,p_3=1/8$ and $M_i=0$. Inequality (1) forces $r_i=d_i=0$ in every orientation. Equality also implies
$$
I=3\ \Longrightarrow K=0,\qquad
I<3\ \Longrightarrow K\in\{I,I+1\}. \tag{3}
$$
Whenever two matched signs are red, the two diagonal signs are opposite almost surely, by the last section of [half-cap.md](half-cap.md). For instance $b=c=+$ implies $A=-a$.

## 3. The law of six signs up to two parameters

Average the experiment over uniform permutations of the three roles. This symmetrization will also be used for every one-dimensional moment below. There are parameters
$$
0\le v\le1/3,\qquad v\le u\le 2v
$$
which give the whole symmetrized joint law. Regard a plus as a one, writing $J$ for the number of plus positions shared by input and output. For each fixed input pattern, the following are probabilities of **each individual output pattern** of the indicated kind. Unlisted patterns have probability zero.

| $I$ | $K$ | $J$ | probability |
|---|---|---|---|
|3|0|0|$1$|
|2|3|2|$v$|
|2|2|1|$(1-v)/2$|
|1|1|1|$u$|
|1|1|0|$(2v-u)/2$|
|1|2|1|$(1-v-u)/2$|
|1|2|0|$u-v$|
|0|0|0|$1-3v$|
|0|1|0|$v$|

To verify this let $v=\Pr(A=+\mid a=b=c=-)$ and let $s$ be the probability that a particular red input position stays red when $I=2$. In that case the negative input position must turn red, as noted in §2. Independence of $(A,b,c)$ shows that the lone red position stays red with probability $1-v$ when $I=1$, and that a particular negative position turns red with probability $1-s$ when $I=1$. Conditioning on $a=+$ and using $\mathbb E aA=0$ gives $(0+2s+1-v)/4=1/2$, so $2s=1+v$. Condition (3) gives the $I=2$ rows and $\mathbb E[K\mid I=1]=2-2v$. Define $u=\Pr(K=J=1\mid I=1)$. The remaining entries follow by subtraction. Nonnegativity gives the stated range, and conversely that range suffices for the displayed probabilities.

In particular
$$
\mathbb E ABC=3v-1,\qquad \mathbb E ABc=u.
\tag{4}
$$
For the first identity one can use $\Pr(A=B=C=+)=3v/8$ and the vanishing first and second sign moments. For the second, $\Pr(A=B=+\mid c=+)=(2s+u-v)/4=(1+u)/4$ and $A,B$ are each unbiased conditional on $c$ with $\mathbb E AB=0$.

If the map $(x,y,z)\mapsto(x',y',z')$ sends the uniform measure to within $o(1)$ in total variation of uniform, the output has asymptotically independent fair signs by the same triangle count. Thus $v=1/3$ and $u\ge1/3$ in this case.

## 4. Alternating matchings as a stationary binary sequence

After choosing the ordering of the parts, take $w,z$ uniformly as the two symbol lines and $x$ as a uniform row. Put $p=H_z^{-1}H_w$ and read the doubly infinite sequence
$$
X_{2j}=f_w(p^j x),\qquad X_{2j-1}=f_z(p^j x).
$$
The averaging over role orderings makes this sequence stationary. A shift by two just changes the initial row. For a shift by one, interchange row and column roles and interchange the two symbol lines, starting at column $H_w x$. Indeed the first new edge is the $z$-edge at that column and the next is the $w$-edge at row $px$. All choices are still uniform.

The five entries from $-2$ to $2$ are
$$
(A,b,c,a,B).
$$
The placement of $a,b$ is important. Here $z'=w$, $y=H_w x$, $y'=H_z x$, $x'=p x$. Thus the symmetrized law in §3 gives every five-entry window. Write $c_j=\mathbb E X_0 X_j$ in the limit. In particular $c_1=c_2=c_3=c_4=0$. Also
$$
u=\mathbb E X_{-2}X_0 X_2
=\mathbb E_{w,z,x} f_w(p^{-1}x) f_w(x) f_w(px).
\tag{5}
$$
The last average includes the choices of the part ordering. It is a three-point correlation on a single line, distinguished from the two-point walk $D_w$.

## 5. Short-window certificate

The following further inequality is forced by stationarity:
$$
\boxed{11v+4c_6+2c_7\ge 1.} \tag{6}
$$
Here is a finite integer certificate, implemented without external libraries in [code/check_codex_lags.py](code/check_codex_lags.py). Encode plus by one and minus by zero. The parameter region in §3 is the convex hull of $(u,v)=(0,0),(1/3,1/3),(2/3,1/3)$. For each of these three laws multiply the five-window probabilities by 48. This gives nonnegative integers. The union of the supports comprises 23 words. Define $h$ on five-letter words by the following list, zero elsewhere.

| word | $h$ | word | $h$ |
|---|---:|---|---:|
|00000|3|00001|−22|
|00100|−4|00101|6|
|00111|4|01000|−3|
|10010|−3|10101|10|
|11011|−8|11100|−5|

For the three endpoint laws the unnormalized sums of $h$ are $24,-64,-64$, so $\mathbb E h=(1-11v)/2$. Form every eight-bit string $s$ with all its five-windows in the union of supports. Connect its seven-bit prefix to its seven-bit suffix with weight
$$
h(s_0\ldots s_4)-2X_0X_6-X_0X_7,\qquad X_j=2s_j-1 .
$$
There are 56 states and 89 such edges. Starting from the zero potential on states, perform 56 rounds replacing each value by the maximum of its old value and the old predecessor values plus the corresponding edge weights. The resulting integer potential has range $[0,26]$. The script checks **each** edge weight is at most the potential at its end minus the potential at its start. The computation can equivalently be verified by the following pseudocode with exact integer operations.

~~~text
P = zero array
repeat 56 times:
    Q = copy of P
    for (x,y,w) in edges: Q[y] = max(Q[y],P[x]+w)
    P = Q
for (x,y,w) in edges: assert w <= P[y]-P[x]
~~~

In the limit all four five-windows of an eight-block are supported on the allowed words, by stationarity and the union bound. The mean potential difference is zero, so $\mathbb E h\le2c_6+c_7$, proving (6).

## 6. A conditional strict density gap

Suppose a family of full Latin squares satisfies (2) for every sequence of signs of asymptotically zero cut discrepancy in the three projections, including along subsequences. Suppose in addition the symmetrized correlations always satisfy
$$
\limsup\big(11\mathbb E X_{-2}X_0X_2+4c_6+2c_7\big)<1
$$
where here the $c_j$ denote the corresponding finite averages. Then there are $\epsilon,\delta>0$ such that all sufficiently large hosts in the family have at least $\delta n^3$ red configurations whenever the red density is at least $1/2-\epsilon$. Otherwise take a sequence of counterexamples with errors tending to zero. The half cap forces density tending to one half and the three cut discrepancies tending to zero. Passing to limits gives (6) and $u\ge v$, a contradiction.

For example, under (2) and $c_6,c_7=o(1)$, a single-colour obstruction forces a line three-point correlation at least $1/11-o(1)$. If the output map is asymptotically measure-preserving, the stronger $1/3-o(1)$ bound holds without these two lag tests. The argument does not assume or prove these mixing properties on arbitrary hosts. The exponent-two group tables already have $D_w=I$. Finding a way to control the forced line correlation, or a substitute that works without (2), remains open.

## 7. A product application

[Product gap §§3–5](product-gap.md) verifies the hypotheses in a family of bounded-order Latin products and gives a direct $c_6+c_7\ge1/4$ at $u=v=0$. The separate argument in [product phases](product-phases.md) bypasses all five finite connectivity tests for the strict gap. It does not show vanishing of the same line moments on an arbitrary table.
