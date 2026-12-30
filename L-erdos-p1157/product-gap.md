# Finite connectivity conditions for a strict density gap in long products

[PROOF, provisional hand proof for independent audit] This applies the one-axis result of [fibre degree](fibre-degree.md) to the test in [single switch](single-switch.md). All products are full Latin tables. The marked set of cells can vary arbitrarily with all coordinates. This note treats a density neighbourhood of one half and does not address all fixed positive densities.

## 1. Five finite tests

Orient a Latin table of order $b$ as a list of permutations $H_w$ from rows to columns indexed by symbols. At a uniform symbol $z$ put $p=H_z^{-1}H_w$, with $w$ a given starting symbol. The following are conditional laws, with uniform input. Test connectivity of the bipartite graph of positive probabilities between inputs and outputs, discarding unused output states. The two sides are always separate copies even for a square matrix.

| Test | Input | Random output | Scope |
|---|---|---|---|
| $K$ | $(i,j)$ | $(H_z^{-1}j,H_z i)$ | whole table |
| $D_2$ | $i$ | $p^2i$ | each $w$ |
| $D_3$ | $i$ | $p^3i$ | each $w$ |
| $U$ | $i$ | $(p^{-1}i,pi)$ | each $w$ |
| $V$ | $(w,i)$ | $(z,p^4i)$ | whole table |

Require the tests in each ordering of the three axes. For $K$ the equivalent single-space formulation is connectivity of the undirected graph of moves, since there is a loop at every input and the moves are involutions.

**Theorem.** For every fixed $b_0$ there are $\epsilon,c>0$ depending only on $b_0$ such that in every sufficiently large direct product of tables of orders at most $b_0$ passing the tests, each set of at least $(1/2-\epsilon)n^2$ cells contains at least $cn^3$ unordered four-cell sets on at most seven vertices. Here $n$ denotes the product order. In particular any family of powers of one passing table has the uniform assertion. The hypothesis on the number of copies of each table is unrestricted.

The finite list can be checked without calculating eigenvalues. An example in row-column-entry notation, indexed from zero, is
~~~
4 1 2 0 5 3
2 0 1 5 3 4
0 2 5 3 4 1
5 4 3 1 0 2
1 3 0 4 2 5
3 5 4 2 1 0
~~~
This example is not covered by requiring each matched rectangle to lie in a cyclic Latin subsquare up to isotopy. The matching of the first row to the second on column indices is the six-cycle with image list $(5,2,0,1,3,4)$. A subsquare containing the two rows and the column zero must contain the entire orbit of zero and hence all six columns. Yet the table is not an isotope of the cyclic table, since such an isotope has a disconnected $K$ in an orientation with $H_z i=z-i$ after relabelling. In that case the move preserves $j-i$. Full product tests on the example and other sizes are given in §5.

## 2. Operator estimate

For a finite joint law of input $I$ and output $J$, equip both sets with their marginal probabilities. Let $S$ send functions of the input to their conditional expectations given the output. Then $\|S\|\le1$ and $S$ maps the mean-zero input space to the mean-zero output space. Equality of norms for any input function means that its conditional variance is zero, so it takes equal values at inputs linked through a common output. Connectivity is therefore equivalent to norm strictly below one on the centred space. The statement includes rectangular channels and nonuniform output marginals. In particular $U$ uses the actual law of the pair, which need not be uniform.

Allow products of these tests, fixing the entire starting vector $w$ for the three line tests. All scalar contractions can be bounded by a common $\rho<1$ by the finite order bound. The conditional expectation of a product is the tensor product of the conditional expectations. Terms with different support subsets in the constant/centred decomposition have orthogonal images, including across channels that are rectangular. Thus for an input sign $f$ and any output test $g$ of norm at most one,
$$
            |\mathbb E f(I)g(J)|
                  \le\|\Pi_{\le k} f\|_2+\rho^{k+1}.               \tag{1}
$$
This remains true after averaging over starting lines, with the first term bounded by the square root of the average squared norm. For whole-table tests use degree on the **pair of coordinates** in each factor. Its projection is a subprojection of the one with degree at most $k$ on just one axis and unrestricted dependence on the other.

## 3. Five vanishing moments

If the conclusion fails, pass to product orders tending to infinity with marked density at least $1/2-o(1)$ and $o(n^3)$ marked configurations. By [half cap §7](half-cap.md) and its density bound, density tends to one half, all three cuts tend to zero in signs and (1) of product probes holds in every orientation. The condition $K$ exactly supplies (2) there. Apply [fibre degree (1)](fibre-degree.md) in every orientation. In particular, for the marked sign $f_w(i)$ on the edge $(i,H_wi,w)$, the average over lines of the squared projection onto every fixed degree in $i$ tends to zero. This uses the pivot **column** for the pair $(i,w)$, distinct from the fixed line in the notation of the table.

In (1) send the product order to infinity first, then $k$ to infinity. In each ordering we get the following limits, in the notation of single switch §§1–4.

* For $K$ the sign on the input pair and the sign on the output pair have correlation $r=o(1)$.
* For $D_2,D_3$ we obtain $\mathbb E f_w(i) f_w(p^2 i)=o(1)$ and $\mathbb E f_w(i) f_w(p^3 i)=o(1)$. The first is $d$ for the symbol lines by changing the starting row. The second gives lag six.
* For $U$ take the output function $f_w(p^{-1}i) f_w(pi)$. We obtain $\mathbb E f_w(p^{-1}i)f_w(i)f_w(pi)=o(1)$.
* For $V$ the output function is $f_z(p^4i)$, so lag seven vanishes.

In the line formulas $w,z,i$ are uniform independent. The tests concern finite factors, and have yielded zero limits even when the largest single-factor centred norm is close to one.

## 4. Contradiction and a short proof of the required window test

Here is a restatement of the last step with only the required limiting case. Take independent uniform $x,y,z$ and let $a,b,c$ be the signs at their opposite pairs $yz,xz,xy$. Define $x',y',z'$ by completing those three pairs. Let $A,B,C$ be the signs at $y'z',x'z',x'y'$. Average over all six role orderings. Take limits of the finite sign laws on a subsequence. The inputs $a,b,c$ are independent fair signs by the cuts. So are $A,b,c$ by the matching involution at $x$, and likewise cyclically. If $b=c=+$ then $A=-a$ by (1) of product probes, and likewise at the other pivots.

Let $I,J$ count the input and output positives. The three $r$'s and three $d$'s are the correlations of corresponding input-output signs and of distinct output signs. All are zero by §3. Every noncorresponding input-output correlation is also zero, by the mean squared line biases. For instance fix $y,z$ and vary $x$ to average $B$ on the line $x'$ while $a$ is the sign at a uniform point of this same line after averaging $y,z$. It follows that
$$
                  \mathbb E (J-I)(J-I-1)=3/2 .
$$
The event $I=3$ has probability $1/8$ and forces $J=0$, consuming the entire nonnegative expectation. Thus $J\in\{I,I+1\}$ whenever $I<3$.

Put $v=\Pr(A=+\mid I=0)$ and let $s$ be the chance a particular positive coordinate stays positive when $I=2$. By independence of $A,b,c$ the lone positive when $I=1$ survives with probability $1-v$, and a specified negative then becomes positive with probability $1-s$. Using $\mathbb E aA=0$ gives $2s=1+v$. Put $u=\Pr(J=1\text{ with the same positive}\mid I=1)$. Conditional on $I=1$ the mean $J$ is $2-2v$, so $\Pr(J=1\mid I=1)=2v$. The probability that $J=2$ and the original positive is lost is $u-v$, hence $u\ge v$. Given $c=+$, the probability of $A=B=+$ is $(2s+u-v)/4=(1+u)/4$. Thus $\mathbb E ABc=u$ using the already vanishing first and second correlations in this formula. By the line representation, this is the $U$ moment in §3. Therefore $u=v=0$.

For clarity, read the stationary sequence
$$
      X_{2j}=f_w(p^j i),\qquad X_{2j-1}=f_z(p^j i).
$$
A one-slot shift is obtained by interchanging rows with columns and the two lines, starting at column $H_wi$. Two shifts just change the initial row. At indices $-2,-1,0,1,2$ the signs are $A,b,c,a,B$ with $w=z'$ and $x=i,y=H_w i$. Now $u=v=0$ gives the following five-windows, with $1$ for positive. Each word has probability $1/16$ except $00000,01110$, which have probability $1/8$ each.
~~~
00000 00101 10100 01001 11001 11100 11101
10010 10011 10111 01011 11010 01110 00111
~~~
There is a direct local inequality at this endpoint. Put
$$
 \mathcal A=\{00000,11001,10010,01011,11010\},\qquad
 \mathcal B=\{00000,00101,10100,11100,11101,10010,00111,10111\}.
$$
For each of the 25 eight-bit strings $t_0\ldots t_7$ whose four five-windows are in the list, write $t[i]=t_i\ldots t_{i+4}$. Then
$$
 [t_0=t_6]+[t_0=t_7]\ \ge\
 [t[0]\in\mathcal A]+[t[0]\in\mathcal B]
       +[t[2]=10011]+2[t[1]=11101].                              \tag{2}
$$
Indeed starts in $\mathcal A$ force equality at six. Those in $\mathcal B$ except the last two force equality at seven. For each of the last two the bits at six and seven are opposite. The penultimate charge uses only $10100111,11100111$, each already charged once at seven. The last uses only $01110100$, with both equalities free. These statements also give a short check by extensions of the listed starts. The expectation of the right side is $(6+9+1+2)/16$. Consequently
$$
                            c_6+c_7\ge1/4 .
$$
This contradicts §3. It proves the theorem without the more general potential in [single switch §5](single-switch.md).

## 5. Checks and a broader result

[DATA] [Finite checker](code/check_codex_factor_walks.py). On the displayed order-six table all six orderings pass. An independent construction by role lookups tests the cofactor of the Laplacian on the input vertices, adjacent when they share an output. All 120 integer cofactors are positive, with minimum 16. The checker derives the 14 permitted words from the six signs and checks (2) on all 25 surviving strings out of 256. For the seeded single samples at orders $5,6,7,8,9,10,11,12,14,15,17,21$, the last eight samples pass all tests. The seeded order-six sample in that list differs from the displayed example.

[Product phases](product-phases.md) subsequently removes every connectivity requirement using a palette input. The short-window proof is independent of that input.
