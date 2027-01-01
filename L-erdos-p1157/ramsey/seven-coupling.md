# Adjacent samples with either three-step law

[Provisional hand proof with local Lean checks.] Use the walk $T$ of [two-arm wedge](two-arm-wedge.md) on $G^2$. A step in direction $s$ takes $(x,y)$ to $(xs,ys^{-1})$. All directions used for a single ordinary walk are independent uniform, including the identity. Write $\delta=\mathbb E p$ and $q=\langle p,Tp\rangle$ for $0\le p\le1$.

## 1. A conditional coupling

For a uniform start in any one connected component, or on all of $G^2$, we have
$$
             \mathbb E (2T^3p-1)_+\le q.                          \tag{1}
$$
This strengthens what is needed from an ordinary odd loop. Both three-step laws must be correct **given the same start**. No independence between the two paths is claimed.

Take independent uniform $a,b,c\in G$ and the three-step displacement $(x,y)=(abc,a^{-1}b^{-1}c^{-1})$. Introduce
$$
  u=ab,\quad v=cb,\quad x=abc,\quad xy=[u,v]=uvu^{-1}v^{-1}.
$$
The triple $(x,u,v)$ is uniform by the inverse
$$
       (a,b,c)=(uv^{-1}u^{-1}x,\ x^{-1}uv,\ u^{-1}x).
$$
Step from this displacement by $u$. Put
$$
       x'=xu,\quad y'=yu^{-1},\quad u'=xux^{-1},\quad v'=uvx^{-1}.
$$
Then $x'y'=[u',v']$ by cancellation. Also $(x',u',v')$ is uniform since one recovers $u=x'^{-1}u'x'$, $x=x'u^{-1}$ and $v=u^{-1}v'x$. Applying the preceding inverse at the primed triple gives the second path of three independent uniform steps. Its endpoint is the first endpoint moved by $u$.

Left translate the construction by the start chosen independently of the directions. This gives both conditional laws. Given the directions and a uniform start in a component, the first endpoint is uniform in the same component, since each step permutes it. Thus the middle edge has exactly the stationary edge law after averaging, because $u$ is uniform. If $A,B$ are the two endpoint marks, conditional expectation of $A+B-1\le AB$ at a fixed start gives $(2T^3p-1)_+\le\mathbb E[AB\mid\text{start}]$. Integrate to obtain (1). In particular $T^3p$ exceeds $1/2$ by $o(1)$ in mean positive part when $q=o(1)$.

## 2. A finite two-point bound

For every finite group and every fractional mark,
$$
        \boxed{\quad q\ge .065(\delta-.3225)+.000001.\quad}        \tag{2}
$$
Use the maximum of this line, zero and [two-arm wedge (7)](two-arm-wedge.md) when a larger margin is needed at one third.

Work first with a Boolean mark in one component. Keep $W,Z,V,J,H$ from two-arm wedge §4 and write $h=(2T^3p-1)_+$. For $0\le\delta\le1/2$ put
$$
          D=17/5-22\delta/5,\qquad a=13/27 .
$$
By the definition of $V$ and $T^3p\le(1+h)/2$,
$$
                V\ge -7/5+2\delta/5-(4/5)h.
$$
One cannot simply replace $h$ by its mean in $\mathbb E hZ^2$. To control this weight put $L=6T^2-T-I$. Its multipliers are $1$ at $-1/2$ and $0$ at $-1/3$. Consequently
$$
       Z=B+LZ,\qquad B=(I-L)(p-\delta)=2p+Tp-6T^2p+3\delta .
$$
In particular $|B|\le6$. Since $0\le h\le1$, (1) gives
$$
          (4/5)\mathbb E h Z^2
               \le (288/5)q+(8/5)\|LZ\|_2^2 .                    \tag{3}
$$
In [two-arm wedge (8)](two-arm-wedge.md) use the new bound on $V$, (3) and $|Z\,HZ|\le(a Z^2+(HZ)^2/a)/2$. It follows that
$$
 \begin{split}
 \delta(1-\delta)(1-2\delta)
   &\le (D+a/2)\|Z\|_2^2+\|HZ\|_2^2/(2a)+(8/5)\|LZ\|_2^2+(288/5)q\\
   &\le 6(D+a)\big(q-\delta(3\delta-1)/2\big)+(288/5)q.              \tag{4}
 \end{split}
$$

For the second inequality check at each spectral value $t$ on $Z$ that
$$
       D+a/2+H(t)^2/(2a)+(8/5)L(t)^2\le6(D+a)(t+1/2).             \tag{5}
$$
It suffices to take $D=6/5$ since $t\ge-1/3$. At $-1/3$ equality holds. At $-1/4,-1/5$ substitute $(H,L)=(13/20,-3/8),(457/625,-14/25)$ respectively. On $[-1/6,0]$, use $0\le H(t)\le14/15+3t/5$ and $|L(t)|\le 1+t$. The remaining difference is concave and positive at both endpoints. On $[0,1/2]$ in the spectrum, $0\le H\le1$ and $|L|\le25/24$ by the vertex of the quadratic. These cases exhaust the possibilities. The energy identity [two-arm wedge (3)](two-arm-wedge.md) now gives (4).

## 3. Averaging the estimates

For $\delta\le1/2$ we have $36(D+a)\ge288/5$. Thus (4) shows
$$
        7q\ge \delta(3\delta-1)/2+
                   \delta(1-\delta)(1-2\delta)/(6(D+a)).
$$
The difference of the right side and seven times the line in (2), after multiplication by $6(D+a)$ and writing $t=\delta-129/400$, is
$$
        \frac{579689}{18000000000}+
        \frac{551741}{45000000}t+
        t^2\left(\frac{31151}{1500}-\frac{188}5t\right).
$$
The parentheses are at least 14 and the resulting quadratic lower bound has negative discriminant. For $\delta\ge1/2$ use $q\ge\delta(3\delta-1)/2$. Average the line over components. It extends to fractional marks by independent rounding on $G\times C_N$ as in two-arm wedge §2.

For balanced group lifts and the actual mark excess of [crossed name mixing (1)](crossed-name-mixing.md), at each prescribed pivot this gives
$$
               Q/n^3 \ge \delta^2\big(.065(\delta-.3225)+.000001\big)-b_* .
$$
This allows any sequence of finite groups at density at least $0.3225$ with $\epsilon=o(1)$ on that mark, or sufficiently small positive constant excess. It gives no comparison for an adaptive mark from the host count alone.

## 4. Verification

[SevenCoupling.lean](SevenCoupling.lean) checks both equivalences of triples and the endpoint identity for arbitrary groups, including the order of every inverse. Its four real scalar checks cover the pointwise step in (3), the five cases of (5) given the indicated elementary multiplier bounds, the polynomial and the line. Lean 4.36.0 reported only propext, Classical.choice and Quot.sound among the dependencies. The measure interpretation, representation theory, operator steps and physical application are hand proofs.


**Update.** [Diagonal averaging](diagonal-cost.md) uses (1) with the original edge law and a finer accounting of the conditional variance. It further reduces the threshold at a prescribed pivot to $0.31771$.

