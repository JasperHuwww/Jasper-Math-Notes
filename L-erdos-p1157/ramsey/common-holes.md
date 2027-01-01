# Two changes at density 0.41

[PROOF, provisional, priority independent review] We strengthen the density range for three actual pair owners in [short triangles](../short-triangles.md) and [prism pages](prism-pages.md). The argument is finite and uses arbitrary mixtures with uniform marginals. A separate application uses the ordinary cube statistic. The decimal constants below are exact rationals.

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets, of density $d=|T|/n^2$. On each part fix a random probability law with uniform mean. Two draws on the same axis are conditionally iid given that law. Draws on different axes, including the laws themselves, are independent. There is no restriction on the support sizes.

Use a uniformly random ordering $X,Y,Z$ of the three axes. For this ordering write $F,G,H$ for the pair shadows on $XY,XZ,YZ$. Draw $x,s$ on $X$ and $y,t$ on $Y$. Put $e=F(x,y)$ and, if $e=1$, take the actual $z$ with $(x,y,z)\in T$. Use
$$
     a=F(s,y),\quad b=G(s,z),\quad c=F(x,t),\quad h=H(t,z),\quad r=F(s,t).
$$
All expectations with factor $e$ give zero on nonentries. Define
$$
     P=\mathbb E eab=\mathbb E ech,\qquad
     R=\mathbb E e(1-a)(1-c)bhr.
$$
Thus $P$ changes one letter, and $R$ changes two using two absent crosses. In either success the new triple has all three pairs occupied. We still allow repeated letters and actual targets.

We obtain
$$
 \boxed{ \qquad 1.8736 P+1.159 R
       \ \ge\ 0.00003576+0.583172(d-0.41).\qquad }                 \tag{1}
$$
In particular $\liminf d\ge0.41$ suffices for a positive constant success. The six orientations are averaged. A particular axis or pair of axes cannot simply be specified in advance in (1). The old test in short triangles §2.1 made a prescribed-axis conclusion for its higher density range.

## 2. A reciprocal inequality under the actual sampling

Put $D=\mathbb E eb$, $M=\mathbb E ebh$. By averaging the axes, the four expectations $\mathbb E ea,\mathbb E eb,\mathbb E ec,\mathbb E eh$ all equal $D$. For example, at fixed $x,s$, averaging $eb$ in uniform $y$ gives the normalized common $Z$ degree by the matching at $x$. Interchanging $Y,Z$ now gives the average for $ea$.

Use the constants $d_0=0.41$ and $k=0.2192$. With the actual base $(x,y,z)$ and both laws $\mu$ on $X$ and $\nu$ on $Y$ retained, put
$$
           \alpha=\sum_s \mu(s)G(s,z),\qquad
           \omega=\sum_t \nu(t)H(t,z).
$$
Both are positive almost surely on $e=1$. Then $\mathbb E e\alpha=\mathbb E e\omega=D$, $\mathbb E e\alpha\omega=M$ and
$$
                \mathbb E(e/\alpha),\ \mathbb E(e/\omega)\le1 .     \tag{2}
$$
For the first reciprocal integrate out the $Y$ law and $y$ first, keeping the $X$ law. For each fixed $z$ the total weight of $x$ with this $z$ is $\alpha/n$ because the matching uses just one $y$ per $x$. The contribution after division is at most $1/n$. Reverse the parts for the second bound. We use these one-variable identities before conditioning on the second key.

For $0<p,q\le1$,
$$
 (p-d_0)(q-d_0)\ge-k\left((p-d_0)^2/p+(q-d_0)^2/q\right).
$$
Only $p>d_0>q$ and its transpose need proof. Set $A=p-d_0,B=d_0-q$. The ratio of the parenthesis to $AB$ is
$$
     \frac{A}{pB}+\frac{B}{A(d_0-B)}
        \ \ge\ \frac{A}{pd_0}+\frac{2}{\sqrt{pd_0}}
        \ \ge\ \frac{1-d_0+2\sqrt{d_0}}{d_0}
        \ \ge\ 1/k .
$$
The first minimum occurs at $B=Ad_0/(A+\sqrt{pd_0})$. The expression decreases up to $p=1$. The last comparison follows by squaring the positive rational sides after isolating the radical. Applying this bound and (2) gives
$$
            M\ \ge\ 2(d_0-k)D+(4kd_0-d_0^2)d-2kd_0^2.            \tag{3}
$$

## 3. Two ways to charge the same failed rows

Fix both laws and $x,s$. Use $\nu$ for both $y$ and $t$. Parameterize the two rows of $F$ by
$$
 \begin{split}
   \nu(F(x,\cdot)=1)&=u+z_0,\qquad \nu(F(s,\cdot)=1)=u-z_0,\\
   v=\nu(F(x,\cdot)=1,F(s,\cdot)=0)&=j+z_0,\\
   w=\nu(F(x,\cdot)=0,F(s,\cdot)=1)&=j-z_0 .
 \end{split}
$$
The new $z_0$ measures a degree difference, separate from the actual output $z$. We have $|z_0|\le j\le\min(u,1-u)$. The mass of columns missing at both rows is $1-u-j$. Define
$$
 \beta=\mathbb E_y e(1-a)b,\qquad
 \beta'=\text{the same quantity interchanging }x,s,\qquad
 B=(\beta+\beta')/2,\qquad Z=\beta w+\beta' v-vw .
$$
Then $0\le\beta\le v$, $0\le\beta'\le w$, and
$$
       \mathbb E u=d,\quad \mathbb E (u^2+z_0^2)=D,\quad
       \mathbb E j=d-D,\quad \mathbb E B=D-P .                     \tag{4}
$$
For the square use the two iid column draws in $ec$ and exchangeability of $x,s$.

Here are two joint inequalities:
$$
          \mathbb E Z\le R,\qquad
          M+\mathbb E B(u+j)\le D+P+R .                           \tag{5}
$$
For the first, $e(1-a)(1-c)r$ has mean $\mathbb E vw$. Losing such an occurrence to $b=0$ costs $\mathbb E(v-\beta)w$, and losing it to $h=0$ costs the same after transposing. Use the union bound and exchange the two rows.

For the second, the part of $M$ with $a=1$ costs at most $P$. On $e(1-a)b=1$, the test $h=1$ requires either $c=1$, charged to $ech$, or $c=0,r=1$, charged to $R$, or a column missing at both rows. At the same fixed $x,s$ and laws, the last possibility costs at most $\beta(1-u-j)$. After exchanging the rows this gives $M\le2P+R+\mathbb E B(1-u-j)$, as required by (4). In particular no independence of $b$ and the base column is used. It matters that $u+j$ is the union size of those exact two rows under the column law that supplied $y$.

## 4. A scalar certificate

Throughout the domain in §3,
$$
 B(u+j)+0.159 Z+0.2812\big((u-0.41)^2+z_0^2\big)
       \ge -0.1181+0.1872u-0.026j+0.8736 B.                       \tag{6}
$$
For a direct proof use the abbreviations
$$
 \lambda=.159,\quad C=.2812,\quad L=2Cd_0+.1872,\quad
 T_0=Cd_0^2+.1181,\qquad b_0=.026,\quad a_0=.8736 .
$$
Subtract the right side. The expression is affine in the two choices $\beta,\beta'$ so it suffices to check their four joint endpoints.

* At $0,0$ drop $(C+\lambda)z_0^2$. The remaining quadratic is concave in $j$, so check zero and $\min(u,1-u)$. At $j=0$ the lower bound is $T_0-L^2/(4C)>0$. At $j=u$ on $[0,1/2]$ the quadratic is decreasing and its value at one half is $693/25000000$. At $j=1-u$ the unrestricted quadratic minimum is
$$
     T_0+b_0-\lambda-\frac{(L+b_0-2\lambda)^2}{4(C-\lambda)}
                 =4403/3055000000>0 .
$$
* At $v,w$ drop $(C-\lambda)z_0^2$. The remaining expression is
$$
             Cu^2+uj+(1+\lambda)j^2-Lu-(a_0-b_0)j+T_0 .
$$
* At $v,0$ put $y_1=v/2$, $y_2=w/2$, so $B=y_1$, $Z=0$. All terms involving $y_2$ in the difference are $Cy_2^2+(1-2C)y_1y_2+b_0 y_2$, which are nonnegative. The rest is the preceding quadratic with $j$ replaced by $y_1$ and $1+\lambda$ by $1+C$. The other mixed case is symmetric.

For either coefficient $A$ of the second square, $4CA>1$ and the minimum on the entire plane is
$$
         T_0-\frac{A L^2-L(a_0-b_0)+C(a_0-b_0)^2}{4CA-1}.
$$
The two values in order are $1547369/47444250000$ and $551113933/172302250000$, proving (6).

Average (6), insert (4), then use (5) and (3). The coefficient of $D$ cancels since $2(d_0-k)-1-C+b_0+a_0=0$. The coefficient of $d$ is $4kd_0-d_0^2+2Cd_0+0.1872-b_0=0.583172$. This proves (1).

## 5. Physical consequences

In the applications take the three independent laws of [short triangles §3](../short-triangles.md) from the split cubes, or those of [prism pages §3](prism-pages.md) from the tip pages. Use all three axes for the priors. Formula (1) gives a positive constant in at least one of the tests before any truncation. For a one-axis test integrate out the unused axis first. Choose the fixed cutoffs so that the discarded mass is smaller than the guaranteed positive margin. The projection bounds, two absent crosses in $R$, and arguments for physical injectivity are unchanged, allowing the selected orientation to depend on the table. For the prism-only bound take the maximum second moment over all three directions. Both inputs work at ordinary cube statistic $K=o(n)$.

In particular, for $\liminf d\ge.41$ and $K=o(n)$ the three-owner conclusions of [ladder lengths §7](ladder-lengths.md) and [three costs §§1–5](three-costs.md) apply with their other hypotheses unchanged. To preserve slack after the preparation deletion in those arguments it suffices that the total fraction temporarily removed be less than $10^{-5}$ in addition to the earlier requirements, by (1). This supplies $\gg n^3/K$ distinct originally missing targets for each demand, with the three pair owners still present after the common small deletion. These are statements about short certificates and owners, without an additional occupied pair of tips.

## 6. Reproduction

[DATA] [check_common_holes.py](check_common_holes.py) verifies the five continuous quadratic bounds and their combination with (3) by rational arithmetic. A separate grid check of the reciprocal estimate uses 2,809 points. With seed 14220101 it tests 576 law choices across 544 tables, including overlapping nonuniform conditional laws. The six orders give 3,456 orientation tests, 431,998 occupied records and 95,994 conditional row comparisons. In 431 experiments the double test has positive probability. These data check the implementation of the averaging, not the physical transfer in §5.
