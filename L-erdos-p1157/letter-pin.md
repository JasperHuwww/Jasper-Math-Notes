# Query the actual matching letter

[PROOF, provisional hand proof] This argument applies on a single partial Latin table. It needs no transports and no assumption on seven-slot counts. It leads to the nine-slot estimate in [letter pages](letter-pages.md).

## 1. Two endpoint alphabets

Use parts $X,Y,Z$ of size $n$. Write $d_x=\deg_T(x)/n$, $\delta_x=d_x-1/2$, and write $F,G$ for occupancy of $XY,XZ$. For a probability vector $p$ on $X$ put
$$
 d_p=\sum_x p_x d_x,\quad
 S(p)=\frac1n\sum_{(x,y,z)\in T,s}p_xp_sF(s,y)G(s,z),\quad
 E(p)=\frac1n\sum_{(x,y,z)\in T,s}p_xp_s1_{\{F(s,y)=G(s,z)\}} .
$$
Use the homogeneous quadratic definitions of $S,E$ also for subprobabilities. The equality sign in $E$ is deliberate. The answering functions on the disjoint union of $Y,Z$ are
$$
               b(y,s)=F(s,y),\qquad b(z,s)=1-G(s,z).
$$
Each actual entry gives **opposite** answers at its own letter $x$. Independent-query disagreement on that entry is exactly the probability of equality of the two occupancies at $s\sim p$.

For $d_p>0$ take the law of $(x,y,z)$ assigning weight $p_x/(n d_p)$ to an actual entry. Use $I_p$ for the mutual information in bits of $y,z$ in this law. For every fixed $c>0$,
$$
  d_p\ge c\quad\Longrightarrow\quad
    E(p)\gg_c\frac1{1+I_p}\gg_c\frac1{\log(2+n\sum_x p_x^2)}.       \tag{1}
$$
In fact randomly order the two endpoints by an independent fair coin. Their common marginal is on $2n$ inputs. Their information is $1+I_p$ since their types are complementary and both inputs reveal their own type. With $x$ as the pinned query, each endpoint-query projection is at most $p_x/(2n d_p)$ by Latin uniqueness. The genuine pinned disagreement is one. Apply [pin information §1](pin-information.md) with $D=1/d_p$, independent query law $p$, and $e=E(p)/d_p$. Before the random ordering, relative entropy of the endpoint law from the uniform product is at least $I_p$. By Jensen it is at most $\log_2(n\sum_x d_xp_x^2/d_p^2)$, proving the second bound.

## 2. A finite version with no entropy

Here is another useful proof. For integers $l\ge1$ and $0<a\le1$ one has
$$
 \frac1n\sum_{(x,y,z)\in T}p_x(1-D_p(y,z))^l
    \le \sqrt{2a n\sum_x d_xp_x^2}
                   +\frac{2(1+\log_2(1/a))}{l},                  \tag{2}
$$
where $D_p(y,z)=\Pr_{s\sim p}\{F(s,y)=G(s,z)\}$. For a library of $j$ iid letters, predict on a fresh letter by a single uniform representative of each observed answer word among the $2n$ inputs. A word of frequency less than $a$ accounts, together with all other such words, for at most $4an^2$ ordered pairs with equal words. For pairs in $Y\times Z$ this is at most $2an^2$ by symmetry. Thus the mass of equal light words in the entry measure $p_x/n$ is at most the square root in (2), by Cauchy and unique $YZ$ ownership. On equal heavy words the common prediction at the pin $x$ errs at one endpoint. The sum of both error masses is bounded by twice the mean heavy-word error on an independent uniform input with fresh query, since each $x$ appears at most once at any given endpoint. Average over $0\le j<l$ and apply the clipped-increment bound [pin collisions (1)](pin-collisions.md). The left hand side for $j$ is decreasing in $j$, giving (2).

For instance if $d_p\ge1/4$ take $a=1/(512 n\sum p_x^2)$ and $l=\lceil 32(1+\log_2(1/a))\rceil$. Then the right side is at most $1/8$ and $E(p)\ge1/(8l)$ by Bernoulli's inequality. More generally the mass in $p_x/n$ with $D_p\le\epsilon$ is $O(\epsilon\log((2+n\sum p_x^2)/\epsilon))$ for $0<\epsilon\le1/2$, by taking $l=\lfloor1/\epsilon\rfloor$ and $a=\epsilon^2/(n\sum p_x^2)$.

## 3. Converting disagreement to actual occupancy

For $\lambda$ of mass $b$ put
$$
  L\lambda=\Big(\sum_s\lambda_s(F(s,\cdot)-1/2),
                        \sum_s\lambda_s(G(s,\cdot)-1/2)\Big)
$$
in the direct sum of two uniform $L^2$ spaces. Exactly
$$
            E(\lambda)=2S(\lambda)-\|L\lambda\|^2
                                    -b\sum_s\lambda_s\delta_s .   \tag{3}
$$
Indeed $1_{\{a=b'\}}=2ab'-(a+b'-1)$ for bits, and the signed term is [transported degree (2)](transported-degree.md) with both measures equal. On an individual probability law $p$, Jensen gives $\|Lp\|^2\ge 2(d_p-1/2)^2$. Thus
$$
      2S(p)\ge E(p)+d_p(2d_p-1).                                 \tag{4}
$$
Keeping $E(p)$ is important at half. The same calculation for arbitrary laws does not pay anything for concentration of the **opposite** pair of parts.

For a simple sharpness example take $X=[k]$ padded with isolated points to $n=2^k$, and $Y,Z$ two copies of the Boolean $k$-cube. For letter $i$ use the matching from $y_i=1$ to the result of changing bit $i$ to zero. This is partial Latin. For $p$ uniform on the $k$ letters, $d_p=1/2$ and $E(p)=S(p)=1/(2k)$, entirely from repeated letters. Here $I_p=k-\log_2(2k)+O(1)$ as $k$ grows. Indeed the pair entropy is $k-1+\log_2 k$ and each marginal has density at most two relative to uniform. This shows the logarithmic order for arbitrary letter laws. The ambient density tends to zero, so it leaves the page application open.
