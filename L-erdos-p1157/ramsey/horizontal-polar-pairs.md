# Polar line pairs give spatial and horizontal supersaturation

[PROOF mod LIT, provisional hand proof. Independent challenge requested.] We use [horizontal percent §§1–2](horizontal-percent.md) as a planar input and the matched conic step of [horizontal ovoids §4](horizontal-ovoids.md), based on the [global gap source](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/). The earlier projection estimate at ordinary secants and the assumption of an independent mark are both unnecessary for the following argument.

## 1. Statement

In projective three-space over $\mathbb F_p$ fix a nondegenerate alternating pairing. For a point set $A$ let $B$ be the number of **unordered distinct** perpendicular pairs in $A$. We obtain
$$
          \boxed{\quad p\ge10^7\text{ prime},\quad
                |A|\ge .99 p^2\quad\Longrightarrow\quad
                   B>10^{-5}p^3.\quad}                              \tag{1}
$$
In particular this implies [horizontal percent (7)](horizontal-percent.md). The exponent is the random-set scale. It allows linearly many conflicts per chosen point.

## 2. A global line count

By taking a subset suppose $n=|A|=\lceil .99p^2\rceil$. Assume $B\le10^{-5}p^3$. Write
$$
     N=(p+1)(p^2+1),\qquad R=p^2+p+1,\qquad M=(p^2+1)R
$$
for the point count, points per plane and line count, respectively. There are $R$ lines on a point and $p+1$ planes on a line. Each point is on $p+1$ totally isotropic lines, hence there are $N$ such lines, the fixed lines of polarity.

For $k_L=|A\cap L|$ let $I$ count occupied lines. Define $J$ to count nonisotropic lines $L$ for which both $L,L^\perp$ are occupied, counting both directions. Such partners are disjoint. A fixed ordered perpendicular pair $a,b$ can account for at most $p+1$ such $L$, since $a\in L\subset b^\perp$. Hence
$$
                 J\le 2(p+1)B,\qquad
                 I\le (M+N)/2+J/2.                                \tag{2}
$$
The second bound takes at most one occupied member per nonfixed orbit plus one extra for a doubly occupied orbit. Put $w(0)=0,\ w(k)=(k-1)(k-2)/2$ for $k\ge1$. The support identity on each line gives
$$
           H:=\sum_L w(k_L)
                 = I-nR+\binom n2
                 \le (M+N)/2+(p+1)B-nR+\binom n2.                  \tag{3}
$$
For a uniform pole $z$, let $m_z=|A\cap z^\perp|$ and $h_z=\sum_{L\subset z^\perp} w(k_L)$. Thus
$$
            \mathbb E h_z=H/(p^2+1)<.000061p^2.
$$
For example with $r=1/p$ the right side of (3) divided by $p^4$ is at most
$$
 \tfrac12(1+r^2)(1+r+r^2)+\tfrac12 r(1+r)(1+r^2)
      +(1+r)10^{-5}-.99+\tfrac12(.99+r^2)^2.
$$
This is increasing up to $r=10^{-7}$ and is below $.000061$ there.

## 3. Many poles on conics

The uniform polar plane is an ordinary uniform projective plane section. Its mean size is $nR/N$, between $.99p$ and $.99p+1$. Indeed $pR=N-1$ and rounding up adds at least $.01$ to $.99p^2$ since $p$ is coprime to ten. Its variance is at most its mean, at most $p$, since distinct points have nonpositive inclusion covariance by $(p+1)N\le R^2$. Thus fewer than $.124$ of poles have $|m_z-nR/N|>.0009p$. On all other planes $0\le p+2-m_z\le.011p$. By Markov fewer than $.763$ have $h_z>.00008p^2$.

Let $E_z$ count perpendicular pairs in $A$ whose joining line passes through $z$. Its mean is $B/(p^2+1)$, so at most $.0001$ of poles have $E_z>.1p$. Also fewer than $.000001$ of poles lie in $A$. Therefore more than $.11p^3$ outside poles meet all three bounds. Use the actual section $A\cap z^\perp$ with **no** adjoined point. By [horizontal percent §§1–2](horizontal-percent.md) some nonsingular rational conic contains at least $.9878p$ of these chosen points. It contains $z$ as well. If it did not, at most $(p+3)/2$ lines through $z$ would meet the conic. At least $.9878p-(p+3)/2>.1p$ of these would be secants with both points chosen. Such pairs are perpendicular, since any line in $z^\perp$ through $z$ is isotropic. This would contradict the bound on $E_z$.

## 4. Counting opposite occupied secants

For each retained pole choose one conic as above. Make a record $(a,\ell,z)$ whenever $a$ is a chosen point on this conic, $\ell=az$. There are at least $.1p^4$ records with at most $n(p+1)$ keys $(a,\ell)$. Cauchy gives more than $.009p^5$ ordered pairs with the same key and different poles. Indeed $T$ records give at least $T^2/(n(p+1))-T$ such pairs, increasing in the relevant range. Each ordered pole pair $z,w$ occurs at most once, since $\ell=zw$ and the first conic has just one point on that line besides $z$.

In the two polar planes the shared line is a secant of both conics. The opposite pole lies off each conic, since it is distinct from the pole and the chosen point on that line. By the [matched-pencil argument](horizontal-ovoids.md) with the shared line at infinity, at least $p/4-5\sqrt p/4-4$ common finite parameters are secants to both conics. The matching is polarity on spatial lines. In fact a line $L\subset z^\perp$ through $w$ distinct from $\ell$ has partner $L^\perp\subset w^\perp$ through $z$, also distinct from $\ell$. It is nonisotropic since the only isotropic line of $z^\perp$ through $w$ is $\ell$. The number of parameters spoiled by absent points, counting even the poles as absent, is at most $2(.0122p+1)$. Thus more than $.22p$ parameters per pole pair give a line counted by $J$.

A fixed directed line $L$ in this count has $w\in L$ and $z\in L^\perp$, at most $(p+1)^2$ possibilities. For each such pair it is counted at most once. Therefore
$$
             .009p^5\cdot .22p < J(p+1)^2
                  \le 2\cdot10^{-5}p^3(p+1)^3 ,
$$
which is impossible. This proves (1).

## 5. All horizontal dimensions at once

For $m\ge2$ write $V=\mathbb F_p^m$, $\mathcal H=V\oplus\wedge^2 V$, with $(u,z)\sim(v,w)$ for $u\ne v$ and $w-z=u\wedge v$. For any mark $A\subset\mathcal H$ of fraction $x$ and $e(A)$ induced undirected edges we obtain
$$
    \frac{2e(A)}{|\mathcal H|(p^m-1)}
                 \ \ge\ \frac{.0018}{p^2-1}(px-.99)_+.             \tag{4}
$$
This is a finite count at the plane scale, which is higher than the limiting density threshold in [horizontal percent §4](horizontal-percent.md).

In dimension two $(u,z)\mapsto(1,u,z)$ identifies horizontal edges with perpendicular pairs for the pairing $aw-bz-\det(u,v)$ on $(a,u,z),(b,v,w)$. Let $s$ be the number of marks. For each of the $p+1$ directions in the first coordinate, the lines obtained by left translation of the corresponding horizontal one-space partition the chart into $p^2$ cliques. The translation law is $(u,z)(v,w)=(u+v,z+w+u\wedge v)$. The different directions use disjoint edges. Thus $e(A)\ge(p+1)(s-p^2)$ by summing $\binom j2\ge j-1$. Combining with (1),
$$
               e(A)\ge .0009p(s-.99p^2)_+ .
$$
Use (1) up to $s\le(1+10^{-5})p^2$ and the clique estimate thereafter.

Average the last bound over uniform two-spaces $U$ and their left cosets of $U\oplus\wedge^2 U$. The mean marked size of a uniform coset is $p^3x$. Each edge stays in a common coset for a fraction $(p^2-1)/(p^m-1)$ of the choices of $U$, exactly when its direction lies in $U$. Conditional on this, the coset is selected with probability $p^3/|\mathcal H|$. Jensen gives (4). This counts actual edges directly, with no sampling limit or inverse theorem.

## 6. Scope of the checks

The [integer and rational checker](check_horizontal_polar_pairs.py) tests the endpoint constants, counts on 22 spatial configurations at 3 and 5 including the full space and occupied planes, 24,840 directed pole-line records and 4,226 horizontal two-space cosets in dimension three. The large-prime assertion is proved by the argument above, subject to the geometric inputs. The small orders test the incidence identities without assuming the large-prime conclusion.
