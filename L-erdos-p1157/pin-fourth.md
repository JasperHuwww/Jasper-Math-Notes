# An averaged transport test for actual four-sets

[PROOF, provisional hand proof] The endpoint information bound permits a common transition **after averaging the matching label**. Only one transition is specified. The table can have any positive density. No hypotheses about the supply of short proofs, number of names, ordinary cubes or the other two pivot orientations enter the test.

## 1. Statement

Take a partial Latin table $T\subset X\times Y\times Z$, all parts of size $n$. Use $F$ for the shadow on $XY$, $f=2F-1$, and $M_z(x,y)=1_T(x,y,z)$. Let $B$ be any symmetric, positive semidefinite, nonnegative substochastic transition on $Y$. It may depend on the whole table. Put
$$
 \begin{split}
        A&=\mathbb E_z M_z B M_z^{\mathsf T},\qquad
        \alpha=\frac1n\sum_{x,s}A(x,s),\\
        k&=\operatorname{tr} B,\qquad
        \eta=\frac1{n^2}\sum_{x,s,y,t} A(x,s)B(y,t)
            1_{\{f(x,y)f(x,t)f(s,y)f(s,t)=-1\}} .
 \end{split}                                                       \tag{1}
$$
If $\alpha>0$ take $P(x,s)=A(x,s)/(n\alpha)$ and let $I=I_P(X;S)$ in bits. Count ordered pairs of distinct entries through the same actual $z$ with both crosses occupied by $q$. Each unordered four-set on at most seven physical vertices gives at most twelve such ordered pairs. Write $N$ for the number of these four-sets.

For $0<a\le1$ and integer $l\ge1$ put
$$
       \Phi=l\eta+2a\alpha+
              \frac1a\left(\frac{I}{l}+h_2(\eta/\alpha)\right).
$$
We will prove
$$
       \boxed{\quad
       \alpha^2\le4\Phi+3k/n+3\sqrt{kq/n^3},
        \qquad
       N\ge\frac{n^3}{108k}(\alpha^2-4\Phi-3k/n)_+^2 .\quad}        \tag{2}
$$
The inequality holds for every $a,l$. As usual $h_2$ is binary entropy. In particular for fixed $\alpha_0>0$, whenever $\alpha\ge\alpha_0$,
$$
            1\ll_{\alpha_0} (1+I)\eta+k/n+k q/n^3 .              \tag{3}
$$
To use (3) without computing information one can substitute
$$
              I\le \log_2\big(\|A\|_{\rm Frob}^2/\alpha^2\big)
                 \le\log_2(k/\alpha^2).
$$
This follows as in [pin information (7)](pin-information.md), since $0\le A\le 1$ in operator order and the matching restrictions cost no trace. For a stochastic $B$, $\alpha\ge d^2$ with $d=|T|/n^2$. Indeed the indicator of the columns in a matching has quadratic form at least the squared constant projection. Average and use Jensen. Thus at fixed positive density, $k=o(n)$ and $\eta=o(1/\log(2+k))$ imply $\Omega_d(n^3/k)$ genuine ordered successes at the chosen orientation. A sufficiently small fixed multiple in each smallness condition also suffices. See also [the one-step proof](pin-collisions.md) for a distributional result and tighter support localization.

## 2. Two incident steps suffice

At each $z$ index the actual entries by $i=(x_i,y_i,z)$ and use
$$
                 C_z(i,j)=B(y_i,y_j),\qquad d_{ij}=f(x_i,y_j).
$$
Thus $C_z$ is a principal restriction, $d_{ii}=1$. Count a step $i,j$ with weight $C_z(i,j)/n^2$ and a path $i,j,h$ with weight $C_z(i,j)C_z(j,h)/n^2$, summed also over $z$. The total masses are $\alpha$ and at least $\alpha^2$, by Cauchy on the row sums padded to $n^2$ positions. Both step marginals of the path are bounded by the step law.

We claim that the following failures each have mass at most $\Phi$ in their respective laws:
$$
           d_{ij}\ne d_{ji},\qquad d_{ih}\ne d_{ij}d_{jh}.        \tag{4}
$$
For the first use row endpoints $(x_i,x_j)$ with query $(y_i,y_j)$. For the second use the **same** row endpoints with query $(y_j,y_h)$. In both cases the bit tested at $x$ is $f(x,y)f(x,t)$ for a query $(y,t)$, so a disagreement is the indicated failure. Let the independent query law put mass $B(y,t)/n$ on $(y,t)$ and the rest on a dummy query with constant bit. The independent error is $\eta/\alpha$. Divide either actual sampling by $\alpha$ to obtain $W$ of [pin information §1](pin-information.md). The endpoint projection is $P$ for a step and dominated by $P$ for a path.

For the step, given either row and the two columns the entries are forced, so both query projections of $W$ are at most $B(y,t)/(n^2\alpha)$. For the path at the second row, $x_j,y_j$ determine the label, and the incoming column sum is at most one. At the first row, fix $x_i,y_j,y_h$. The remaining sum of weights before division by $n^2\alpha$ is at most
$$
                       B(y_j,y_h)\sum_{y_i}B(y_i,y_j)
                       \le B(y_j,y_h).
$$
Indeed $x_i,y_i$ determine $z$, and then the other two columns determine their entries. This is the projection at which the third entry could otherwise introduce an extra factor of $n$. Apply (2) of pin information with $D=1/\alpha$ and multiply by $\alpha$ to obtain (4).

By reversal the second failure in (4) has the same bound on the reversed path. Except on mass $4\Phi$, both steps have equal signs in their two directions and both length-two signs multiply along the path. If neither step has both signs positive, both are doubly negative. The two outer signs are then positive. Thus one of the three intervals has a double hit, possibly a repetition.

## 3. Repeated and distinct hits

The total weight at the ends of an interval of length $b=1,2$ is bounded by $C_z^b(i,j)/n^2$. Its diagonal sum over labels is at most $k/n$, since $C_z$ is a positive semidefinite contraction with trace at most $k$. On the genuine successes use Cauchy with $\sum_z\operatorname{tr} C_z^{2b}\le nk$. This costs at most $\sqrt{k q/n^3}$. Summing the three intervals proves (2). For (3), a violating sequence would have $\eta(1+I)\to0$. Take $a$ small depending only on $\alpha_0$ and $l$ a sufficiently large fixed multiple of $1+I$ rounded up, so $4\Phi<\alpha_0^2/2$ eventually. This contradicts (2).

## 4. Interpretation for a column partition

Partition the columns into $k$ arbitrary nonempty classes and take $B$ to average on each class. Its trace is $k$. The independent experiment in (1) chooses a uniform actual pivot, then two matched rows via columns in one class, allowing the missing mass. It tests their relative shadow signs on two columns of an **independent** class drawn with probabilities proportional to class sizes, using independent uniform samples in that class. Equivalently
$$
  \eta=\frac1{2n}\sum_{x,s} A(x,s)
                 \sum_C \frac{|C|}{n}\operatorname{Var}_{y\in C}
                             (f(x,y)f(s,y)).                       \tag{5}
$$
Thus vanishing witnesses at a fixed positive density force this averaged variance to be $\gg_d1/\log(2+k)$ for every partition with $k=o(n)$. The estimate allows a different partition for every table.

In [transported fourth §1](transported-fourth.md) a step must be dominated by a row and a column transition separately at each fixed label. Here the row transition appears only in the independent test and the aggregate endpoint law. There is no lower bound assumed for the common mass on individual matchings. The information cost enters in passing between the independent query and the two actual queries. The present result does not force any transition to have sufficiently small error in an arbitrary dense table.

## 5. Localizing the two endpoints

Only entries of $C_z$ and $C_z^2$ occur in the hit terms of §3. Hence (2),(3) hold with $q$ replaced by $q_B$, the ordered distinct hits for which $(B+B^2)(y_i,y_j)>0$. The corresponding $N_B$ counts distinct four-sets giving such a hit at the chosen orientation. For a partition this requires the two matched columns to lie in the same class. One can also keep the exact finite estimate
$$
      \alpha^2\le4\Phi+\frac1{n^2}
         \sum_{z,i,j}(2 C_z+C_z^2)(i,j)
                        1_{\{d_{ij}=d_{ji}=1\}},                 \tag{6}
$$
including diagonal entries. It follows directly from the path count before Cauchy. For equal classes the last term is at most $3k/n+3kq_B/n^3$ since every nonzero step has weight $k/n$ and $C_z^2\le C_z$ entrywise.

At arbitrary positive density, the conclusion therefore imposes a test on every candidate free sequence. Even if the aim is only to find one witness, for every partition with $k=o(n)$ the relative row signs in (5) must have mean variance at least a constant times $1/\log(2+k)$. [Examples](pin-examples.md) give the sharp order for the same-class conclusion.
