# One prescribed page direction really can lose a logarithm

[PROOF, provisional hand proof] The starting idea is the syndrome representation $c+e_j$ and the named matching role of the parallel Ramsey thread's Hamming-code proposal (2027-01-01). We change the address map to a field dilation, without an outer array of active positions. The three roles behave differently. In particular this is a sharpness example for **one** axis of [letter entropy §6](letter-entropy.md), not for a maximum or for unrestricted four-set counts.

## 1. Statement

There are full Latin tables of order $n$ coloured with two colours. Each colour $T$ has degree exactly $n/2$ at every vertex, and for each fixed $a>0$ the construction can be taken with
$$
      K(\log n)^a=o(n),\qquad \log K\sim\log n .
$$
For the designated axis $B$ we have, with the raw letter tests of [letter pages](letter-pages.md),
$$
      \mathbb E_D S_B(\lambda_D)=\Theta(1/\log K),               \tag{1}
$$
including if we omit repeated endpoints. On both remaining axes $P,W$ the raw success has positive lower limit. At the $B$ pivot alone there are $(1/16+o(1))n^3$ ordered actual double hits in either colour. Thus it is possible to have a small single-letter success test in a direction with many real witnesses.

## 2. A full table with a moving coordinate

Let $q=2^k\ge8$, $E=\mathbb F_q$, $V=\mathbb F_2^E$, and put
$$
  \sigma(v)=\sum_{i\in E} i v_i,\qquad
  C=\ker\sigma,\qquad \ell(v)=\sum_i v_i\pmod 2 .
$$
Write $e_i$ for a unit vector. Set $R(r)=r$ except $R(0)=1$. All parts have order $h=q2^q$. Use the following three inputs, with $p,b,w$ denoting physical names:
$$
     p=(v,r)\in V\times E,\qquad
     b=(c,j,t)\in C\times E^2,\qquad
     w=(u,s)\in V\times E .
$$
Use the rule
$$
         s=r+t,\qquad i=R(r)j,\qquad u=v+c+e_i,\qquad
         \text{colour}=v_i+\ell(c).                              \tag{2}
$$
At $p,w$ the value $i=\sigma(v+u)$ is forced and $R(r)\ne0$ determines $j$. The other two inversions are direct. This proves Latin uniqueness and fullness. On $b,w$ the colour reads $u_i+c_i+1+\ell(c)$. On $p,w$ it reads $v_i+\ell(v+u)+1$. At fixed $p$ use the uniform parity of $c$, at fixed $w$ use the uniform bit $c_i+\ell(c)$ for each $r,j$, and at fixed $b$ use the uniform $v_i$. These are balanced. Indeed $\ell$ and $\ell+c_i$ as functionals do not belong to the span of the syndrome coordinates, since the nonzero functions in that span have weight $q/2$. This also shows that any two different $v$ bits are independent and uniform conditional on $\sigma(v)$.

## 3. Two closures at one key in the full table

First use the uncoloured table. Draw a uniform ordered key on an axis, follow its three matching steps from a uniform input on a second axis, and close the path with the unique letter on the first axis. Repeat from an independent uniform input with the **same key**. This gives exactly the full raw page-pair law in the original denominator. Removing all diagrams incompatible with the colour gives the raw law of $T$, without normalization. In particular an upper bound on the probability of an event in the full experiment bounds its mass in the colour law. Every individual closure is uniform in the full law.

At any axis the time coordinate of the closure is fixed by the three key times. Each of the two vector outputs is a sum of the three key vectors plus four unit vectors by (2), where $c$ is the vector in the $B$ role. Thus the two vector outputs differ on at most eight coordinates. The following three calculations also give a diffuse extra parameter.

**Key on $B$.** Denote the key letters by $b_1,b_2,b_3$ and go $P,W,P,W$. Put $d=t_1+t_2$. With initial time $r$ the second $P$ time is $r+d$. The new $B$ index $j_*$ satisfies
$$
                  j_*=j_1+\frac{R(r+d)}{R(r)}(j_2+j_3).          \tag{3}
$$
For $d\ne0$, $j_2\ne j_3$, the map is injective off the two times $0,d$, by the formula $1+d/r$. The other keys have probability at most $2/q$. Consequently two closures have the same $j_*$ with probability at most $5/q$.

**Key on $P$.** Use $p_1,p_2,p_3$, put $R_i=R(r_i)$, $\alpha_i=\sigma(v_i)$, $r_*=r_1+r_2+r_3$. Go $B,W,B,W$ from a letter of index $j$. The second $B$ index is $(\alpha_1+\alpha_2+R_1j)/R_2$. The new $P$ syndrome is
$$
        \alpha_3+ R(r_*)j+R_3
              \frac{\alpha_1+\alpha_2+R_1 j}{R_2}.               \tag{4}
$$
If the four times avoid zero, the coefficient of $j$ is $(r_2+r_3)(r_2+r_1)/r_2$. Outside keys of probability at most $6/q$ the two syndromes are thus independent uniform.

**Key on $W$.** Use $w_1,w_2,w_3$, $\beta_i=\sigma(u_i)$. Go $B,P,B,P$ from a letter of time $t$. Write $r=s_1+t$, $d=s_2+s_3$. The second $B$ index differs from the first by $(\beta_1+\beta_2)/R(r)$. Hence the new $W$ syndrome is
$$
                \beta_3+\frac{R(r+d)}{R(r)}(\beta_1+\beta_2).     \tag{5}
$$
The same argument as for (3) bounds the coincidence probability by $5/q$. Starting the open path at the other end reverses the order of the three key letters and gives the same averaged law.

## 4. Testing at a fresh entry

In the designated role write the two closures as $b=(c,j,t)$ and $b'=(c',j',t)$. Pick an independent uniform $p$ and complete at $b$ to $w$. The two colours through $b'$ at $p,w$ sum to
$$
       (v_{i'}+\ell(c'))+(u_{i'}+c'_{i'}+1+\ell(c'))
        =1+1_{\{j=j'\}}+(c+c')_{i'},\qquad i'=R(r)j'.             \tag{6}
$$
If the sum is one, the two required positions cannot both have the chosen colour. Coincident indices cost at most $5/q$, a zero $j'$ costs at most $1/q$ by uniformity, and for any nonzero $j'$ the fresh $i'$ puts at most $2/q$ on a point. Only eight coordinates can affect the last term. The assignment constraints and the base colour only decrease the upper bound. This gives $22/q$ for the raw $B$ success.

Here is why it is important to specify the direction. At $P$ write the closures as $(v,r),(v',r)$ and put $a=v+v'$, $d=\sigma(a)$. Except for mass $O(1/q)$ we have $d\ne0$. At an independent uniform $b$ the address $i$ is uniform. At $p',b$ the colour differs from the original by $a_i$, so it agrees except with probability at most $8/q$. At $p',w$ the address is $i+d$ and the colour difference from the original is
$$
                    v_{i+d}+v_i+a_{i+d}+\ell(a).
$$
Except on $o(1)$ of uniform vectors $v$, for every $d\ne0$ the bit $v_{i+d}+v_i$ is balanced up to $o(1)$ on uniform $i$. For a fixed $d$ the $q/2$ disjoint pairs give independent fair bits, so a deviation threshold $q^{-1/4}$ and a union bound suffice. The sparse vector changes at most eight positions. Conditional on $i$ the base colour is fair by $\ell(c)$, and the two differences are already fixed. Therefore at a good pair of $P$ closures the base and both required pairs all have the prescribed colour with probability $1/4+o(1)$.

At $W$ write the two closures as $(u,s),(u',s)$ with $a=u+u'$ and $d=\sigma(a)\ne0$ outside mass $O(1/q)$. Use fresh $b$. The colour difference at $b,w'$ is $a_i$, while at $p,w'$ it is
$$
               u_{i+d}+u_i+c_{i+d}+c_i+1+\ell(a).
$$
The base colour $u_i+c_i+1+\ell(c)$ and this last difference are independent fair bits conditional on $i$. Indeed the two linear forms on $c$ have weights $q-1,2$ and their sum has weight $q-1$, excluding the syndrome span. Hence the success probability is again $1/4+o(1)$. On either axis the compatible page-pair law has mass at least $2^{-8}$ by the rectangle bound at half. The exceptional sets were charged in the larger full law, proving the positive lower limits.

## 5. Cube scale and actual witnesses

For the uncoloured table the parameter $K/h$ is the probability of identical output at two closures in §3. It is at most $5/q$ by (3). For either colour the same bound holds. Conversely a pair at $B$ with positive mass has a common time, at most eight vector differences, and at most $q$ possibilities for the second index. Thus each first output has at most $q\sum_{i=0}^8\binom qi$ partners. The trace of the raw positive semidefinite matrix $A_1$ is $K$ and dominates its squared Frobenius norm. Since the total mass in $A_1/h$ is at least $2^{-8}$, Cauchy gives $K\ge 2^{-16}h/(q\sum_{i=0}^8\binom qi)$. This proves $\log K\sim\log h$.

To ensure negligible diagonal errors, take the direct product with a fixed number $b_0>a$ of independent uncoloured copies of the rule, each with a smaller field size $q'$ the greatest power of two at most $q/\log_2 q$. Read colour only on the first copy. All the raw success masses are unchanged by fullness of the extra factors. The parameter $K/n$ multiplies, giving $O(q^{-1}(5/q')^{b_0})$. The same support bound on each factor proves $\log K\sim\log n\sim q\ln 2$. This gives the stated scale for any fixed $a$. The lower bound in (1) follows from [letter entropy (6)](letter-entropy.md) since the colour degrees are exactly half. Repeated matches cost at most $K/n$.

For actual crossings take $b$ uniform and two independent $p,p'$ in its matching with completed $w,w'$. Condition on $b$, the two times and both input syndromes. If $\sigma(u)\ne\sigma(u')$, the two bits of $v$ used at $p,w$ and $p,w'$ are different coordinates. The two bits of $v'$ used at $p',w'$ and $p',w$ are likewise at different coordinates. In the $P,W$ reading the parity constants use $\ell(v+u')$ at a cross. To freeze them, condition additionally on the two parities $\ell(v),\ell(v')$. The coordinate pairs remain independent uniform since every linear combination of syndrome and parity rows has weight $0,q/2$ or $q$. Thus the four colours are independent and fair. The excluded syndrome tie costs $1/q$ before conditioning. This proves the claimed ordered count, with at most $n^2$ repeats, also on the enlarged product. The example does not give a sparse host for the unrestricted problem.

## 6. The genuine localized four-set mass also has logarithmic order

In the designated direction consider a further test. Under the raw pair law for $b,b'$, pick uniform $p$, complete $p,b$ and $p,b'$ in the colour, and require **both** crosses of this matching at $p$ in the colour. This is the weighted hit $H_B$ of [pin collisions §2](pin-collisions.md), with the matching letter $p$ and shifted endpoint part $B$. The upper bound $H_B\le\mathbb E_D S_B(\lambda_D)$ is immediate. There is also a lower bound of order $1/q$. This gives a case where filling in the fourth entry costs only a bounded factor relative to the designated single-shift success, even though both probabilities vanish.

First use only the principal factor of order $h$. On keys satisfying $j_2=j_3$, equation (3) gives $j_*=j_1$, and the unit vectors cancel in pairs in (2). Thus $c_*=c_1+c_2+c_3$ and the entire closure is fixed. The key event has probability $1/q$. Its contribution to $\mathbb E b_D$ in the **colour** is at least $1/(16q)$. Write $d'(w,w')$ for the number of common $P$ neighbours in the colour shadow on $P,W$. In a page on $p,w,p',w'$ the second and third keys lie at $p'$, and impose a common index on the entries at $w,w'$. Conditional on $w,w'$, the two syndromes determine the indices at any given $p'$ by $\sigma(v'+u)/R(r')$ and $\sigma(v'+u')/R(r')$. Hence they agree exactly when $\sigma(u)=\sigma(u')$, independent of $p'$. The restricted count is exactly
$$
              \sum_{\sigma(u)=\sigma(u')} d'(w,w')^2.
$$
There are $h^2/q$ such ordered pairs. The sum of $d'$ on them is at least $h^3/(4q)$ by Cauchy on the sizes of the $q$ neighbour classes of each $p'$ of degree $h/2$. This gives $h^4/(16q)$, as required. Cauchy again on keys of probability $1/q$ now gives $\mathbb E 1_{\{j_2=j_3\}} b_D^2\ge 1/(256q)$. The closures there agree in the principal factor. Thus on adding the ignored factors of §5, **all** the tests use just the same principal entry, with probability $1/2$ of the prescribed colour. The mass of hits is at least $1/(512q)$ on these keys alone. Repetition in the entire product costs $o(1/q)$ by §5. This proves $\Theta(1/\log K)$ for the distinct-arm weighted test as well.
