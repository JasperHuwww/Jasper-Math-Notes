# Dense partial Latin squares with a stretched exponential saving

[PROOF, provisional hand proof] The unconditional opposite-cross rule in [three stars §4](three-stars.md) gives a stronger saving for every fixed density strictly below half. This argument uses the original version of the construction. The odd-parity variant in [compressed stars](compressed-stars.md) does not give the needed unconditional rule.

## 1. Results

For every fixed $\delta<1/2$ with $\delta>0$ and all sufficiently large $n$, there is a partial Latin table of order $n$ and density at least $\delta$ in a full Latin table with at most
$$
                   n^3\exp\big(-c_\delta(\log n)^{1/3}\big)       \tag{1}
$$
four-sets on at most seven points. The constant $c_\delta$ is positive. One can at the same time take two disjoint such partial tables, exchanging the two colours in the construction. In particular for every fixed $\eta>0$ one may cover a proportion $1-\eta$ of a full Latin table and two-colour that mark, with the sum of the two monochromatic counts bounded by (1) with a positive constant depending on $\eta$.

On a single set of size $v$, for every fixed $0<\rho<1/3$ take $n=\lfloor v/3\rfloor$ and $\delta$ strictly between $3\rho/2$ and $1/2$. This gives linear triple systems of density $3|E|/\binom v2\ge\rho$ with the corresponding bound in $v$. As in [three stars §7](three-stars.md), one can also take these marks in actual Steiner triple systems along the orders $3n+1$ for $n\equiv2\bmod 6$.

Thus no fixed power of $\log n$ in the denominator of a cubic lower bound suffices at any such density. The argument does not give $O(n^{3-\gamma})$ for fixed $\gamma>0$. It leaves the original existence question open.

## 2. A product and two opposite tails

Take a positive integer $l$, a real $0<\epsilon<1/2$, and set
$$
          k=2\lceil 2l^2/\epsilon^2\rceil,\qquad
          m=\lceil4k/l\rceil,\qquad b=2^{3m-1},\qquad A=(mb)^k .
$$
Take the direct product of $k$ copies of the original full Latin table in [three stars §§2–4](three-stars.md), each with any base of order $m$. Let $w$ be the word in $\{0,1\}^k$ of the $k$ original colours. Use the two disjoint marks
$$
          E_-=\{|w|\le k/2-l\},\qquad
          E_+=\{|w|\ge k/2+l\}                                  \tag{2}
$$
with $|w|$ the number of ones. Under a uniform entry, and even with any one of the three vertices fixed, $w$ is uniform on the binary cube. Indeed each factor has the conditional balance and the factors are sampled independently. Thus each mark has density at least $1/2-\epsilon/2$. To check the estimate, the $2l-1$ middle levels together have mass at most $(2l-1)/\sqrt{k+1}\le\epsilon$. The central level probability for $k=2h$ is $\prod_{j=1}^h(2j-1)/(2j)$, whose square is at most $\prod_{j=1}^h(2j-1)/(2j+1)=1/(2h+1)$.

Fix any of the three pivot conventions. Take a uniform actual pivot and two independent uniform vertices on the first remaining axis, and form the two matched ends and the two crosses in the full product. In coordinate $j$ let $I_j$ be the event that the two matched ends use the same base cell. The $I_j$ are independent with probability $1/m$ since the matched first-axis vertices have independent uniform base indices. On $I_j^c$ the two crossed colours are opposite **for all colours of the matched ends**. Hence the number of agreements of the two crossed words is at most $L=\sum_j1_{I_j}$.

Any two words in the same mark (2) agree in at least $2l$ coordinates. For the lower mark their ones cover at most $k-2l$ positions in total, and for the upper mark use zeros. Consequently even the event that just the two crosses are in one common mark has probability at most
$$
        \Pr(L\ge 2l)
          \le \binom{k}{2l}m^{-2l}
          \le \left(\frac{e k}{2lm}\right)^{2l}
          \le (e/8)^{2l}\le e^{-2l}.                            \tag{3}
$$
The binomial bound follows by using the term of degree $2l$ in $(1+2l/k)^k$. This charges both marks together. In particular it bounds the sum of ordered monochromatic square counts at each pivot by $A^3e^{-2l}$, including repetitions. Any monochromatic four-set on at most seven points contributes at least two such ordered squares over the three pivots by the elementary partite classification in [three stars §5](three-stars.md). The total number of these sets is at most $3A^3e^{-2l}/2$.

## 3. Exact host order and parameters

For $n$ large, use
$$
             l=\left\lfloor
                  \left(\frac{\epsilon^4\log_2 n}{2000}\right)^{1/3}
                \right\rfloor                                  \tag{4}
$$
provided $l\ge1$. Since $k\le5l^2/\epsilon^2$, $m\le5k/l$ and $\log_2 A\le4mk\le500 l^3/\epsilon^4$, we have $A\le n^{1/4}$.

Use the product and transversal prolongation in [compressed stars §4](compressed-stars.md), with this order $A$ as the first factor, any Latin table of order $A$ as second factor, and an odd cyclic factor of largest odd order $q\le n/A^2$. The product order $n_0=A^2q$ satisfies $n-n_0<2\sqrt n$. Before prolongation mark by the first factor alone. The projected three-vertex sampling law is unchanged, so (3) still applies. After prolongation keep exactly the surviving marked triples. At most $(n-n_0)n_0$ old cells are removed, and the density of each mark on the final table is at least $1/2-\epsilon/2-O(n^{-1/2})$. No witness consisting entirely of retained triples is new, since counts within a mark depend only on that mark. Thus
$$
                     N(E_-)+N(E_+)\le \tfrac32 n^3 e^{-2l}.        \tag{5}
$$
This proves §1 by choosing $\epsilon$ fixed and small. One may thin either mark arbitrarily, in particular to any smaller desired cardinality.

For a varying $\epsilon\to0$ with $\epsilon^4\log n\to\infty$ we get the same conclusion (4)–(5) at density tending to half. For example $\epsilon=1/\log\log n$ gives a saving $\exp(-(\log n)^{1/3-o(1)})$ in each of two colours covering $1-o(1)$ of a full Latin table. The construction leaves out the middle levels. A uniform estimate of this strength for a two-colouring covering every cell does not follow.

## 4. The law of the four colours

There is a converse for this product method. Allow an arbitrary number of factors, each from [three stars §§1–5](three-stars.md), with arbitrary base orders $m_j\ge1$. The mark may be **any** subset $\mathcal A$ of the words, of uniform density $\delta>0$. Write $n$ for the product order and $S=\sum_j m_j$. At each pivot let $D,D'$ be the two crossed words and $A,B$ the two matched words. For $f=1_{\mathcal A}$ put
$$
     \beta=\mathbb E f(D)f(D'),\qquad
     Q=\mathbb E f(D)f(D')f(A)f(B).
$$
Here $Q$ is normalized by $n^3$ and includes repetitions. We will show
$$
                 Q\ \ge\ \beta^4,\qquad
                 \beta\ \ge\ \exp(-C_\delta S^{1/3}).            \tag{6}
$$
In particular the power $1/3$ in (1) is optimal for the entire class of such word tests on these product tables. Since $S\le\log_2 n$, subtracting repetitions and dividing by at most four for the ordered readings at a fixed pivot still leaves $n^3\exp(-O_\delta((\log n)^{1/3}))$ distinct witnesses for large $n$. An additional independent Latin factor ignored by the mark does not affect (6).

In one coordinate with base order $m$ the law is the following mixture.

* With probability $1-1/m$ take $A,B,D$ independent fair bits and put $D'=1+D$ in binary addition.
* With probability $1/m$ take the same three independent fair bits and put $D'=D+A+B$.

Indeed use pivot $Z$ and fix the actual pivot and the two base rows. The internal rows $x,x'$ are independent uniform. By [three stars (3)](three-stars.md) the two matched colours use their independent $X$-to-$Z$ bits. If the base rows are different, the crossed colour $D$ includes the independent $X$-to-$Y$ bit of $x$ at the other column. Its remaining term is determined by $x'$ and the pivot, and the other cross is opposite. If the base rows agree, $D$ uses the selected $X$-to-$Y$ bit of $x$ and its counterpart in the second column, still independent of both matched colours. Adding all four readings on the common base rectangle gives zero. Rotation proves the other two cases.

In particular the crossed words are uniform with independent coordinate transitions
$$
                     \Pr(D'_j=D_j)=p_j=1/(2m_j).
$$
Conditional on both crossed words, the two matched bits are a common fresh fair bit on an agreement. On a disagreement they are fair with probability $(m_j-1)/(2m_j-1)$ of agreeing with each other. These conditional draws are independent across coordinates. For $m_j\ge2$ the latter correlation in absolute value is at most $1/3$. For $m_j=1$ the matched bits on a disagreement are opposite.

## 5. A binary inequality

Let $X,Y$ be individually uniform binary words with independent coordinate pairs whose correlations in absolute value are at most $1-a$, $0<a\le1$. For nonnegative $F,G$ we use
$$
          \mathbb E F(X)G(Y)\ge
          (\mathbb E F^a)^{1/a}(\mathbb E G^a)^{1/a}.             \tag{7}
$$
Here is a short proof of this reverse hypercontractive estimate. For a single bit normalize the means to one, so the two functions have values $1\pm x,1\pm y$ with $0\le x,y\le1$ in either order. The left side is at least $1-(1-a)xy$, which is at least
$\sqrt{1-(1-a)x^2}\sqrt{1-(1-a)y^2}$ by squaring. For the power mean of $1\pm x$ it remains to show
$$
           \left(\frac{(1+x)^a+(1-x)^a}{2}\right)^{1/a}
                        \le\sqrt{1-(1-a)x^2}.
$$
The logarithmic derivative on the left for $0\le x<1$ equals $-L/(1-xL)$ where $L=\tanh((1-a)\operatorname{arctanh} x)$. By concavity of $\tanh$ on the nonnegative axis, $L\ge(1-a)x$. This bounds the derivative from above by the logarithmic derivative on the right. Integrate from zero and use continuity. Zero means are trivial. Apply the one-bit result on the last coordinate conditional on the others, then induct with the two sectional power means. This proves (7).

## 6. From the two crosses to all four positions

If all $m_j\ge2$, conditional on $D,D'$ fix the common matched bits on the agreement set. Apply (7) with $a=2/3$ on the remaining coordinates to two copies of $f$ with those common bits. Jensen over the common bits gives conditional matched success at least $\delta^3$. Thus $Q\ge\delta^3\beta$ in that case.

To include order-one bases, collect their bits in a vector space $U$ (possibly zero). For the remaining coordinates condition just on the set $J$ of crossed agreements. In these coordinates the crossed words have the form $(z,x),(z,\bar x)$ with $z$ on $J$ and $\bar x$ the bitwise complement, with $z,x$ independent uniform. In $U$ the crossed words are $d,d+c$ for independent uniform $d,c$. Conditional on $J,c$ let
$$
 \begin{split}
 b(J,c)&=\mathbb E_{d,z,x} f(d,z,x)f(d+c,z,\bar x),\\
 w(d,z)&=\mathbb E_x f(d,z,x),\qquad
 g(J,c)=\mathbb E_{d,z} w(d,z)w(d+c,z).
 \end{split}
$$
The inner $x$-average of the product is at most the smaller of the two means, hence at most their geometric mean. Thus $b(J,c)^2\le g(J,c)$. Conditional on **all** crossed readings, the matched words in $U$ are a fresh uniform pair $(e,e+c)$ with the indicated difference, by §4, and their common bits on $J$ are fresh uniform $z'$. Apply (7) on the other coordinates. The conditional probability of two matched successes is at least
$$
        \mathbb E_{e,z'}(w(e,z')w(e+c,z'))^{3/2}
                  \ge g(J,c)^{3/2}\ge b(J,c)^3.
$$
This lower bound depends just on $J,c$. Weight by the two crossed successes and average to obtain $Q\ge\mathbb E b(J,c)^4\ge\beta^4$.

## 7. A simultaneous change of all agreement probabilities

Put $\lambda=\tfrac12 S^{-1/3}$ and $q_j=\max(p_j,\lambda)$. Under the new crossed law with agreement probabilities $q_j$ the event that both words pass has probability at least $\delta^{1/\lambda}$ by (7) with $a=2\lambda$. For the likelihood ratio $R$ of the new law relative to the original, in the original law we have
$$
 \mathbb E R^2
  =\prod_j\left(1+\frac{(q_j-p_j)^2}{p_j(1-p_j)}\right)
  \le \exp\left(4\lambda^2\sum_j m_j\right).
$$
Cauchy gives $\beta\ge\delta^{2/\lambda}\exp(-4\lambda^2 S)$, proving (6) with $C_\delta=1+4\log(1/\delta)$. The proof makes no lower-bound assumption on the least base order. It constrains arbitrary tests of the colour word alone. Allowing further access to the actual vertices or to the internal lists goes beyond this converse.

## 8. At exactly half the original product method changes order

For these same tests of the word alone, write $M=\max_j m_j$. At density $\delta\ge1/2$ we have the stronger estimate
$$
                        Q\ge \beta/512\ge 1/(2048M).              \tag{8}
$$
In particular at density exactly half the smallest ordered success probability on this product is $\Theta(1/M)$, attained in order of magnitude by taking a single colour on a largest coordinate. In view of $M\le\log_2 n$, even allowing arbitrary products and arbitrary word tests of density half can save only one power of $\log n$. The rule [compressed stars (3)](compressed-stars.md) evades this restriction by changing the full table and the joint law.

Indeed, average $f$ in the order-one coordinates to get $\rho(z,x)$ on the remaining word. In the crossed law the order-one coordinates are independent across the two slots, so $\beta$ is the pairing of $\rho$ against itself through the remaining product transition. Each coordinate has nonconstant eigenvalue $-(1-1/m_j)$, so all nonconstant eigenvalues of the product have absolute value at most $1-1/M$ by the binary character basis. Hence
$$
       \beta\ge\delta^2-(1-1/M)\delta(1-\delta)\ge1/(4M),
       \qquad \beta\ge2\delta^2-\mathbb E\rho^2 .
$$
For each $J,c$ in §6, write $w(d,z)$ as its $d$-mean plus the centered remainder. The squared norm of the remainder is at most $\mathbb E_{d,z,x}(f(d,z,x)-\rho(z,x))^2=\delta-\mathbb E\rho^2\le\beta$. The mean part contributes at least $\delta^2$ to $g(J,c)$, the mixed terms vanish and translation by $c$ is isometric. Thus $g(J,c)\ge\delta^2-\beta$. If $\beta\le1/8$, §6 now gives $Q\ge (1/8)^{3/2}\beta$. Otherwise $Q\ge\beta^4\ge\beta/512$, proving (8). This also bounds the total monochromatic count for **any two-colouring determined by the words**, since one class has density at least half.

## 9. Finite checks

[DATA] [Checker](code/check_codex_star_tails.py) compared the entire 16-atom law in §4 with $786624$ ordered matched squares over all three pivots of the tables of orders 4 and 64. It aggregated exact joint counts for $197144$ word subsets in eight products by subset summation, including order-one factors, and tested the lower comparisons of §§6,8. There were $2380$ exact tail tests through 68 coordinates, using the number of common ones among the agreement coordinates. These checks do not certify the limiting claims.
