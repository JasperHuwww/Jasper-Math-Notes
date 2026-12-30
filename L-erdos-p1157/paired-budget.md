# A row budget from two pivots

[PROOF, provisional hand proof for independent audit] This is a second proof and extension of [quadratic refinement](quadratic-refinement.md). The needed pieces from that argument are the size recursion and the sampled increment. Neither the triangle-density calculation nor the reverse **column** refinement is necessary here. The weak approximation is taken **after** the stopping partition and its accuracy depends on the number of stopped classes.

**Further results.** [Dyadic angles](dyadic-angles.md) gives the endpoint $p=1$ of (3), including growing classes and thin rows. [Positive cost](positive-cost.md) quantifies the first positive moment.

## 1. Statement

Consider a partial Latin table with parts $X,Y,Z$ of sizes $a,b,c$. Set $n=\max(a,b,c)$, assume $b,c\ge n/5$ and allow $a<n/5$. Write $F,G$ for its occupied pairs on $XY,XZ$ with signs $f,g$. Use just $Q_Z,Q_Y$ of [paired refinement §1](paired-refinement.md), with repetitions included. For a nonempty table put
$$
     v=\frac{a^2\min(b,c)}{Q_Z+Q_Y},\qquad
     h=\log^* v-\log^*\big(\max(K,n/a)\big)
$$
using base two and zero iterations at input at most one. Let $K\ge1$ and assume $h\to\infty$. Take any $\epsilon\to0$ with $\log(1/\epsilon)=o(h)$ and
$$
                     \mathbb E f,\ \mathbb E g\ \ge -O(\epsilon).       \tag{1}
$$
Neither an upper density hypothesis nor an angle count at $X$ is needed.

For any partition of $X$ into at most $K$ classes let $u_R(y)$ be the mean of $f(x,y)$ over $x\in R$, with class weights $|R|/a$. Then
$$
      \boxed{\quad \mathbb E_{R,y} u_R(y)^2
                  +\mathbb E f\le o(\epsilon).\quad}                    \tag{2}
$$
The same holds for $g$ on the same or a different partition. For each fixed $1<p\le2$,
$$
     \mathbb E |u_R(y)|^p=O_p(\epsilon),\qquad
                  \mathbb E (u_R(y)_+)^p=o_p(\epsilon) .               \tag{3}
$$
Here and below the subscripts only specify dependence on the exponent. The following local form of (2) also holds with the **original** class means,
$$
   \mathbb E_R\left(\mathbb E_y\big[u_R(y)^2+u_R(y)\big]\right)_+
                                                           =o(\epsilon). \tag{4}
$$
In particular at first order the energy of a class is paid by its own degree deficit. An assertion with the positive part **inside** the column average does not follow. Applying (4) on a refinement also gives it on the original partition by Jensen.

## 2. The stopped classes and a second approximation

Start at the prescribed partition. Use only two energies
$$
      A_p=\mathbb E |u_R(y)|^p+\mathbb E |v_R(z)|^p,\qquad T=A_p+\epsilon ,
$$
where $v_R$ denotes the analogous mean of $g$. Take $p=2$ first. As in [quadratic refinement §§2–3,6](quadratic-refinement.md), at some refinement with $m$ classes every further refinement with at most
$$
    m^+=\left\lceil 2^{(100mn/(a\epsilon))^{C_p}}\right\rceil
$$
classes has gain $o(T)$, taking a sufficiently large fixed $C_p$. Indeed for $\eta\downarrow0$ sufficiently slowly there are at most $O(\eta^{-1}\log(1/\epsilon))=o(h)$ successive gains of at least $\eta T$. The iterated logarithm of $100mn/(a\epsilon)$ increases by a bounded amount per step and starts at most $\log^*(\max(K,n/a))+o(h)$. Thus the remaining height still diverges, also at $m^+$, and $m/(\epsilon^C v)\to0$ for every fixed $C$. By the squared change identity or the Taylor and Hölder estimate there, every allowed refinement has
$\mathbb E |u'-u|^p+\mathbb E |v'-v|^p=o(T)$.

The first-hit proof gives at this stop
$$
            \mathbb E (u_+)^p+\mathbb E (v_R(z)_+)^p=o(T).              \tag{5}
$$
For clarity, omit $r=|R|<\epsilon^2 a/m$ and use $\lceil10mn/(a\epsilon^2)\rceil$ draws from an alphabet of size $\max(r,c)$ for the first orientation. Then the probability of hitting a padded $r$-set is at least $1-e^{-10}$. Split by the rounded partner mean at precision $\epsilon^{2/(p-1)}$ or absence, within the allowance $m^+$. With $P_z$ the matching and $C_z=P_z(R\cap\operatorname{dom}P_z)$, testing with $(u_y+u_{P_z x})_+^{p-1}$ gives
$$
       \mathbb E_R\frac1{cr^2}\sum_z\sum_{y,y'\in C_z}
                                    (u_y+u_{y'})_+^p=o(T)
$$
by the proof of quadratic refinement (5). The summed crossing error is $O(m/(\epsilon^2v))$ and the comparison factor $c/b$ lies in $[1/5,5]$. As in (6) there, keep $|C_z|\ge\alpha r$ first and charge short matchings using $|v_R(z)|^p\ge1/4$ at $\alpha<1/4$. The conversion factor in the one-point law is $b/c$, independent of $a$. Then send $\alpha$ to zero and interchange $Y,Z$. This proves (5) with no use of (1). In particular $a/n$ affects the required numbers of draws and crossing normalization only.

**After** stopping take rectangular block averages $f_0,g_0$ on further partitions, using normalized cut error at most
$$
                              \xi=\epsilon^6 a/(m^2 n).
$$
Start this construction with the stopped classes on $X$. Split both sides of any violating rectangle. At most $2/\xi^2$ splits suffice by squared projection gains, so $X$ has at most $m 2^{2/\xi^2+1}\le m^+$ classes. The other parts have no complexity restrictions. By Jensen over the column classes, the allowed change in the one-sided means and (5) imply
$$
 \|f_0\|_p^p+\|g_0\|_p^p=O(T),\qquad
            \|(f_0)_+\|_p^p+\|(g_0)_+\|_p^p=o(T).                       \tag{6}
$$
This step does not demand cut accuracy inverse in the number of **final** classes.

## 3. Exact comparison within a row class

On a stopped class $R$ write $H_R(y,z)=1$ when the cell on $(y,z)$ has row in $R$ and zero otherwise. Write $r=|R|$ and $u_y=u_R(y)$. Both row and column sums of this matrix are at most $r$. Write $B_Z(R)$ for the number of ordered both-absent angles at $z$ with both rows in $R$, summed over $z$, and $Q_Z(R)$ for the corresponding both-present count. Then
$$
 \boxed{\quad
   \mathbb E_y (u_y+u_y^2)
      +\frac2{r^2 b}\sum_{x\in R,y,z} f(x,y)g(x,z)H_R(y,z)
          =\frac{4(Q_Z(R)-B_Z(R))}{r^2 b}.\quad}                        \tag{7}
$$
Indeed $Q_Z(R)-B_Z(R)$ is the sum of the first cross sign on the ordered pairs, since the two orders give equal sign sums. Thus it equals $\sum_{x\in R,y,z} f(x,y)G(x,z)H_R(y,z)$. Expand $2G=1+g$ and use $\sum_z H_R(y,z)=r(1+u_y)/2$.

In the second term on the left of (7) one may replace $f,g$ by $f_0,g_0$ up to $O(\epsilon^2)$ in **absolute class mean**, even with any additional weight $w_R(y)\in[0,1]$. For the $f$ change, at fixed $z$ the factor $1_R(x)g(x,z)$ is bounded and the other factor $w_R(y)H_R(y,z)$ is a column test. For the $g$ change fix $y$ and use $1_R(x)f_0(x,y)$ and $H_R(y,z)$. For class size $r$ the weighted error bound from the two changes is therefore $O(\xi c/r)$, including its class weight. The total bound on the retained classes is
$$
     O\left(\sum_{r\ge\epsilon^2 a/m}\frac{\xi c}r\right)
             =O\left(\frac{\xi c m^2}{\epsilon^2 a}\right)
             =O(\epsilon^4),                                          \tag{8}
$$
where the sum is over classes. Smaller classes cost $O(\epsilon^2)$ by (9) restricted to their rows, or directly by boundedness and their total size.

The sum of absolute product terms with any $F_0,G_0$ in place of the two signs satisfies
$$
  \sum_R\frac1{arb}\sum_{x\in R,y,z}|F_0(x,y)G_0(x,z)|H_R(y,z)
                  \le \sqrt{c/b}\,\|F_0\|_2\|G_0\|_2 .               \tag{9}
$$
This is Cauchy with the two degree bounds $r$ on $H_R$. For $p=2$, (6) and (9) bound the negative part of the product after replacement by $o(T)$ in class mean, and the full absolute product by $O(T)$. The right side of (7) is bounded above in mean positive part by $O(m/(\epsilon^2 v)+\epsilon^2)=o(\epsilon)$ using the same size cutoff. Hence
$$
            \mathbb E_R(\mathbb E_y(u_y^2+u_y))_+=o(T).
$$
Sum this and its counterpart on $Z$. Condition (1) now gives $A_2\le O(\epsilon)+o(A_2+\epsilon)$, so $T=O(\epsilon)$. Equation (5) proves the second part of (3) at $p=2$. Conditional Jensen returns all conclusions to the original partition. In particular (4) uses convexity of $s\mapsto s^2+s$ before applying the outer positive part.

## 4. Intermediate powers with only the same two counts

Fix $1<p<2$ and run §2 with the same cut target. All the partitions before and after the weak approximation still satisfy the initial height requirement of the quadratic result, with $\log(1/\epsilon)=o(h')$ at their new remaining height $h'$. Thus the two models have squared norms $O(\epsilon)$ by the preceding case applied to their final row partition. By (9), the product term in (7) now costs $O(\epsilon)$ in absolute class mean, also with a factor $w_R(y)\in[0,1]$. Averaging (7), using (1) and the upper bound on $Q_Z(R)$, gives
$$
                  \mathbb E_R \frac{B_Z(R)}{r^2 b}=O(\epsilon).
$$

Write $w_y=(u_y)_-^{p-1}$. On an ordered matching pair at $z$ with $y=P_z x'$ and $d=P_z x$, sum $w_y f(x,y)$ and $w_y f(x',d)$ separately over $R$. Denote these sums by $L_R$ and $L'_R$. As $f(x,y)+f(x',d)\ge-2\,1_{\rm both\ absent}$, the class average of $(L_R+L'_R)/(r^2 b)$ is at least $-O(\epsilon)$. By the weighted expansion for the first term,
$$
      4\mathbb E_R L_R/(r^2 b)
          =\mathbb E_{R,y} w_y u_y(1+u_y)+O(\epsilon)
          =-\mathbb E (u_-)^p+O(\epsilon).                         \tag{10}
$$
The last error uses $\mathbb E|u|^{p+1}\le\mathbb E u^2=O(\epsilon)$ at the stopped partition.

For $L'_R$ at each $R,z$ the test on $(x',d)$ is $1_{x'\in R\cap\operatorname{dom}P_z}w_{P_z x'}1_{d\in C_z}$. Thus the same cut accounting as in (8) replaces $f$ by $f_0$ with total error $O(\epsilon^2)$. In the class-weighted measure on the ordered pairs with denominator $r^2 b$ the marginal of $(x',d)$ is bounded by the uniform law on $X\times Y$. Indeed for each $x'\in R,d$ there are at most $r$ choices of $z$ with $d\in C_z$. The marginal of $y$ at fixed $R$ is also bounded by its uniform law, since $y$ occurs at at most $r$ symbols with at most $r$ partner rows each. Hölder and (6) give
$$
        \mathbb E_R L'_R/(r^2 b)
             \le O(\epsilon^2)+\|(f_0)_+\|_p
                                     (\mathbb E u_-^p)^{1-1/p}=o(T).
$$
Together with (10) this gives $\mathbb E u_-^p\le O(\epsilon)+o(T)$. The identical argument for $g$ and (5) yield $A_p=O_p(\epsilon)$, proving (3).

## 5. Consequences

* With $b=c\ge n/5$ and $a$ possibly smaller, there is no need to assume (1) for the upper density bound. For absolute constants $c_0,C_0>0$ the density is at most
$$
               1/2+C_0\exp(-c_0 h),\qquad K=1 .
$$
Indeed on contrary examples with constants $1/j,j$, take $\epsilon=\exp(-h/j)$ as the comparison scale. Then $h\to\infty$, $\log(1/\epsilon)=o(h)$, (1) holds since the excess is positive, and (2) contradicts the excess. This permits $h$ bounded by enlarging the constant. In particular this gives the same exponential error for two pivots alone on an equal-sided table, including star edge colourings when the distinct-pair counts vanish. It gives no strict gap.
* For **any** table with $b=c=a=n$, and using only the two counts, the signed row degrees $f_x$ satisfy
$$
                  \mathbb E_x (f_x)_+\le C e^{-c\log^*v}.            \tag{11}
$$
There is no lower density hypothesis. If a contrary sequence has mean positive part $s$ with $\log(1/s)=o(\log^*v)$, keep just the rows with $f_x>0$, of relative size $\rho\ge s$. For this subtable both ordered counts can only decrease, its parameter is at least $\rho^2 v$ and its new height with $K=1$ is at least $\log^* v-o(\log^*v)$. Its mean sign is $s/\rho\ge s$ on both sides, contradicting the preceding bound.
* Under (1), the sum of the absolute signed degrees on the row part in probability normalization is consequently $O(\epsilon)$ in the equal-sided setting. Moreover if $\mathbb E f=-\delta\to0$ with $\log(1/\delta)=o(h)$, then the first $r$ singular values of $f/n$ have total squared mass at most $\delta+o(\delta)$ when $h$ in this condition is computed at $K=r$ and tends to infinity. Use the net argument of [height distance §3](height-distance.md) with mesh $\delta$ and (2). The same holds for $g/n$. The two-pivot condition here permits an unrestricted third count.

## 6. Uniform first-order versions and checks

Suppose $a=b=c=n$, $d=|E|/n^2$, $\delta=(1-2d)_+$. For every fixed $\eta>0$ there are positive constants $c_\eta,C_\eta$ such that at every $K\ge1$,
$$
  \max\left\{ B_f(K), B_g(K),\
        \sup_{\mathcal P}\mathbb E_{R,y}u_R(y)^2,\
        \sup_{\mathcal P}\mathbb E_{R,z}v_R(z)^2\right\}
       \le (1+\eta)\delta+C_\eta e^{-c_\eta h}.                         \tag{12}
$$
In the suprema use partitions of at most $K$ classes of the common row axis. The head notation uses ordinary singular values after division by $n$, at rank $\lfloor K\rfloor$. On any contrary sequence with $c_\eta=1/j$ and $C_\eta=j$ the left side $s$ has $\delta\le s/(1+\eta)$ and $\log(1/s)=o(h)$. In particular $h\to\infty$. By [sampled angles (8)](sampled-angles.md), $\mathbb E (u_R(y))_+=o(1)$ and the same holds at the other pivot. Indeed the positive-mean positions are a mask with at most $K$ distinct rows and the single-pivot parameter is at least $v$. Since $u^2+u\le 2u_+$ on $[-1,1]$, this gives $s\le\delta+o(1)$, also in the head case by first using the net with mesh $e^{-\sqrt h}$. Thus $s\to0$. Now apply (2) with $\epsilon=s$ and mesh $s$ in the head case. The loss of height in passing to the net is $o(h)$ and the squared projection loss is at most $s^2$. Thus $s\le\delta+o(s)$, a contradiction. For a deficit bounded below the qualitative mask lemma alone suffices. The two-pivot proof supplies the small-deficit regime.

As an example for unrestricted colour classes, suppose $K_{n,n}$ has a proper edge colouring by $a$ colours with no two-coloured path or cycle of four edges. Take $X$ to be the colours and $Y,Z$ the vertex parts. The two pivot counts with distinct matched edges vanish. Indeed at a shared vertex of two colours the two continuations are exactly the two crosses, forming such a path or cycle if both exist. Conversely the middle pair of any such four-edge path or cycle gives the corresponding pivot. Thus $Q_Z+Q_Y=2n^2$. If $n\le a\le 2n$, the parameter in §1 is at least $n/2$, and the height at $K=1$ is $\log^* n-O(1)$. The proof of §5 uses $b=c$ and $b,c\ge\max(a,b,c)/5$, so the bound is $n/a\le1/2+O(e^{-c_0\log^*n})$. In particular $a\ge(2-O(e^{-c_0\log^*n}))n$. No comparison to the best bounds specifically for complete bipartite graphs is intended.

[DATA] [Local exact checks](code/check_codex_paired_budget.py) on 182 orientations of small partial Latin tables included 386 classes, 1,158 weighted identities, 2,316 cut-error comparisons and 772 signed product estimates. The marginal checks cover the reverse test in §4. In the independent two-colour component check 48 boards passed the star condition and 43 failed, agreeing with the pair of distinct pivot tests on all 91. These checks do not certify the limiting steps.
