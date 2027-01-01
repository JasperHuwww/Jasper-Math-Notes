# One matched step and a distribution bound for sign disagreements

[PROOF, provisional hand proof] The query experiment gives more than a mean obstruction. It controls the entire lower tail under the actual same-label row law. One can work with a single step and a simultaneous row representative for each class of observed words. This also applies to the distinct experiment on punctured cubes.

## 1. Predicting on words of sufficient mass

Let $b(x,q)$ be any sign, with $x$ uniform on $n$ inputs and an independent query of law $\nu$. For a library $L_j$ of $j$ iid queries, take the word of answers at every row. Each word has mass the fraction of all rows producing it. Call it heavy if the mass is at least $a\in(0,1]$. Choose a uniform representative row of each occurring word, using one choice for that entire word. Predict by the representative's bit on a fresh query. If $E_j$ is the probability of a wrong prediction **and** a heavy word, averaged over libraries, representatives, input and fresh query, then
$$
          \sum_{j=0}^{l-1} E_j\le1+\log_2(1/a),\qquad l\ge1.         \tag{1}
$$
In fact, couple the libraries as prefixes. At a given word, condition on the next query. If the smaller child has relative size $p\le1/2$, the expected discrepancy is $2p(1-p)$. This is at most the conditional mean of $\min(1,-\log_2 b')$ with $b'$ the relative size of the child containing the input. Indeed for $p>0$ the latter is $p-(1-p)\log_2(1-p)\ge p+p(1-p)$, and for $p=0$ both vanish. Along each path only heavy parents are charged. Before the final such move the sum of unclipped increments telescopes to at most $\log_2(1/a)$, and the final clipped increment costs at most one. This proves (1), including a possible overshoot at the last move.

Write $D(x,s)=\Pr_\nu(b(x,q)\ne b(s,q))$. Two given rows have identical words with probability $(1-D(x,s))^j$. For any nonnegative $A$ the weight of identical **light** words under the law $A(x,s)/n$ is at most
$$
                    \sqrt{a\,r},\qquad r=\sum_{x,s}A(x,s)^2,      \tag{2}
$$
deterministically. There are at most $a n^2$ such ordered pairs, so this is Cauchy. The bound involves the squared Frobenius norm and permits a very nonuniform row load.

## 2. A one-step test

Let $A,B,k$ be as in [pin fourth (1)](pin-fourth.md). The columns support any symmetric nonnegative positive semidefinite substochastic $B$. For $b(x,(y,t))=f(x,y)f(x,t)$ use the query measure $B(y,t)/n$ with any remaining mass on a constant query. At each $z$ let $i=(x_i,y_i,z)$ be a matching entry, $C_z(i,j)=B(y_i,y_j)$ and $d_{ij}=f(x_i,y_j)$. Use
$$
   H_B=n^{-2}\sum_{z,i,j} C_z(i,j)1_{\{d_{ij}=d_{ji}=1\}},\qquad
   \rho_l=n^{-1}\sum_{x,s} A(x,s)(1-D(x,s))^l .
$$
Here $H_B$ includes repetitions. For every $l\ge1$ and $0<a\le1$,
$$
            \boxed{\quad \rho_l\le 2H_B+\sqrt{ar}
                   +\frac{4(1+\log_2(1/a))}{l}.\quad}              \tag{3}
$$

To prove this fix the library and the representatives. Retain all steps $i,j$ whose rows have the same heavy word. In this block of a fixed matching let $w$ be the representative and $u_i=f(w,y_i)$. Then
$$
    \sum_{i,j\ {\rm in\ block}} C_z(i,j)1_{\{u_i u_j=1\}}
           \ge\frac12\sum_{i,j\ {\rm in\ block}} C_z(i,j) .         \tag{4}
$$
Indeed the difference is half the quadratic form at $u$ on a principal submatrix of $B$. On the query $(y_i,y_j)$, the actual answers at $x_i,x_j$ are $d_{ij},d_{ji}$ because $d_{ii}=d_{jj}=1$. The common prediction is $u_i u_j$. Thus a positive predicted pair gives a double hit unless either prediction errs.

In the step law $C_z(i,j)/n^2$, the projection onto $(x_i,y_i,y_j)$ is bounded by $B(y_i,y_j)/n^2$ since $x_i,y_i$ fix the label and $y_j$ then fixes its arm. The same holds with $x_j$ in place of $x_i$. Removing the common-word restriction only for these error charges gives total expected error at most $2 E_j$ for a library of length $j$ (here the subscript of $E_j$ denotes length). Therefore
$$
                  \rho_j\le2H_B+4E_j+\sqrt{ar}.
$$
Average over lengths $0$ through $l-1$, use (1) and $\rho_j\ge\rho_l$. This proves (3). There is no need to identify the representative with an endpoint or to assume any independence of the library conditional on a true label.

## 3. Consequences for actual hits

Here $r\le k$, and for $q_B$ the ordered distinct hits supported on $B(y_i,y_j)>0$ we have
$$
           H_B\le k/n+\sqrt{kq_B/n^3},
$$
using $\sum_z\|C_z\|_{\rm Frob}^2\le nk$. For a partition into $k$ equal classes, $H_B=k|T|/n^3+k q_B/n^3$ exactly. This support statement requires only the given transition itself.

Taking $a=((1+r)l^2)^{-1}$ gives for $0<\epsilon\le1/2$
$$
    \boxed{\quad
       \frac1n\sum_{D(x,s)\le\epsilon} A(x,s)
           \ \ll\ H_B+\epsilon\log((2+r)/\epsilon) .\quad}        \tag{5}
$$
Take $l=\lfloor1/\epsilon\rfloor$ so $(1-\epsilon)^l\ge1/4$. For $\epsilon=0$ the upper bound is $2H_B$ by sending $l$ to infinity. Thus a subfamily of mass $\beta$ at error at most $\epsilon$ gives $H_B\gg\beta$ if $\epsilon\log((2+r)/\epsilon)$ is a sufficiently small multiple of $\beta$. The family need not be symmetric or regular. With $k/n=o(\beta)$ this yields $q_B\gg\beta^2 n^3/k$, improving to $\gg\beta n^3/k$ in equal classes. These conclusions concern distinct physical entries.

For example, on any free positive-density sequence with $k=o(n)$ and stochastic $B$, the mass carried by $D=o(1/\log(2+r))$ tends to zero. This applies also to the conditional probability after dividing by $\alpha\ge d^2$. The mean criterion of [pin fourth](pin-fourth.md) follows at the $\log(2+r)$ scale by Markov, while its entropy form can use a smaller measured information.

## 4. A separate tail result on rectangle pages

Here take $A=J^X/n^4$, $B=J^Y/n^4$, so $A$ is **not** defined by averaging the transported $B$. Retain the query and notation $D,\rho_l,r$ above. The corresponding experiment is the punctured pin of [pin information §3](pin-information.md) before division by $m_X$. It gives
$$
          \rho_l\ll \sqrt v+u+S_7+
                         \frac{1+\log((2+r)l)}l .                 \tag{6}
$$
Indeed under this subprobability the two projections to a row and a query are each at most uniform times $\nu$. The mass of equal true answers is $O(\sqrt v+u+S_7)$ by (9) there. If both rows produce the same heavy word, a pair with different answers costs at least one prediction error. Thus for library length $j$ the total expected pin mass on identical words is at most
$$
                   O(\sqrt v+u+S_7)+2E_j+\sqrt{ar}
$$
by (2) and the upper bound on the pair marginal. For a lower bound, before the final query transition the endpoint projection is exactly $A/n$. This transition contributes at least a fixed positive mass except on $O(\sqrt v)n$ possible starting columns by [transported overlap §4](transported-overlap.md). The starting column marginal is bounded by $1/n$ even before the identical-word test. The expected pin mass on equal words is therefore at least $c\rho_j-O(\sqrt v)$ for small $v$. For larger $v$ (6) is immediate with a larger absolute constant. Average the two inequalities and choose $a$ as above to obtain (6).

Consequently if $v+u+S_7=o(1)$ then the raw page mass of pairs with independent query error $o(1/\log(2+r))$ tends to zero on every orientation. This is stronger than a lower bound on the mean error alone. The simultaneous concentration and separation statements still do not exclude every dense free table. A separate [sign-pattern test](pin-shattering.md) uses the dimension of sampled responses in place of the logarithm.
