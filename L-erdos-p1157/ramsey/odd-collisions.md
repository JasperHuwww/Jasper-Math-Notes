# Two collisions with a graph of almost entirely intercalate pairs

[PROOF, provisional hand proof] Combine [dense directions §§2–3](dense-directions.md) and [odd row sums §5](odd-row-sums.md). No completion of a partial Latin table is required. Throughout, graphs on a part have ordered edge density with loops absent and denominator $m^2$.

## 1. Statement

Let partial Latin tables of order $m\to\infty$ have $H=o(m^2)$ ordinary holes. Suppose there is one odd signing $F$ of the row-column positions. Let $f_2(a,b)$ be the fraction of all rows lying on transpositions of the relative symbol matchings for $a\ne b$. Put $f_2(a,a)=0$. Then for every fixed $\epsilon>0$
$$
 \begin{split}
 \Pr_{a,b}\big[f_2(a,b)\ge1/4+\epsilon\big]&\le h_*+o(1),\\
 \mathbb E_{a,b} f_2(a,b)&\le
             \tfrac14+\tfrac34 h_*+o(1),\\
               h_*&=\frac{1+\sqrt{3/5}}2.
 \end{split}                                                     \tag{1}
$$
In particular the number of intercalates is at most $(0.91547375\ldots+o(1))m^3/4$, since each is counted four times. This bound concerns one signing, in the chosen orientation. A reduction in the number of intercalates is not a contradiction to existence.

The centered version in §5 improves the second bound to $0.90903786\ldots+o(1)<10/11$. The graph argument works separately with arbitrary signs if on its edges all but $o(m^3)$ triples in aggregate have the signed swap of [dense directions](dense-directions.md). The conclusion in that case is just the bound on the graph density. Its use below with the threshold $1/4+\epsilon$ requires odd signs.

## 2. Two sparse samples with essentially full pair marginals

Use row start $x$ and symbol $a$. Let $\mu_{xa}$ put mass $1/m^2$ on each triple $b,c,d$ satisfying
$$
          L_{ab}x=L_{cd}x,\qquad L_{ab}=M_b^{-1}M_a,
$$
requiring both paths present. Each two-coordinate marginal is bounded by the uniform law, because any two letters determine the third. For example from $b,d$ recover $c$ at $x$ and $M_d L_{ab}x$. Set $\lambda_{xa}=1-\|\mu_{xa}\|_1$. Then
$$
                    0\le \mathbb E_{x,a}\lambda_{xa}
                              \le 4H/m^2 .                        \tag{2}
$$
Indeed the number of two-step paths from rows is the sum of squared column degrees, at least $m^3-2mH$. Squaring their counts at each ordered pair of endpoints and summing gives the total number of collisions, at least $(m^3-2mH)^2/m^2$ for $H\le m^2/2$, which suffices. For larger $H$ the bound is trivial.

For a set $S$ of density $s$, the marginal bounds imply
$$
                   \mu_{xa}(S^3)\ \ge\ s(2s-1)-\lambda_{xa}.      \tag{3}
$$
Indeed retain the first letter in $S$, losing $\lambda_{xa}$ at most beyond its uniform complement, and subtract at most $s(1-s)$ for each of the other two letters outside $S$. Also
$$
        \mu_{xa}(S^3\text{ and specified coordinate equals }u)
                           \le 1_{u\in S}\,s/m.                  \tag{4}
$$
Here any second coordinate in $S$ suffices for the bound.

## 3. What the swap tests forbid

Let $G$ be a symmetric graph on symbols. Suppose the total number of failed signed swaps at **edges** is $o(m^3)$ on each starting part. A swap at $v$ of $a,b$ requires both paths $ab,ba$ present, the same endpoint, and opposite products of signs. Write $N(a)$ for the graph neighbourhood. For $X=(b,c,d)$ use
$$
        S(a,X)=N(a)\cap N(b)\cap N(c)\cap N(d).
$$
Take two independent unnormalized copies of $\mu_{xa}$, called $X=(b,c,d)$ and $Y=(k,i,j)$. Then
$$
  \mathbb E_{x,a}\int_{X\in N(a)^3}
                  \mu_{xa}(S(a,X)^3)\,d\mu_{xa}(X)=o(1).         \tag{5}
$$
In fact these are the two collisions of dense directions (2). The pairs tested by its fifteen swaps are precisely the six edges from $a$ to $X,Y$ and the nine edges between $X,Y$. For clarity, exchange the prefixes in each of $abij,cdij,abak,cdak$ by the word sequence
$$
              uvwx',\ uwvx',\ wuvx',\ wux'v,\ wx'uv
$$
with $x'$ here a letter. Skip the second exchange only for $abak$, where it is a self-swap. If no test fails, the first two words imply that the comparison of the two prefix signs of $ab,cd$ is preserved on passing from $x$ to $L_{ij}x$. The last two imply it reverses on passing to $L_{ak}x$, the same point. In a partial table the first tested prefix is present by the collisions. Success of the first exchange makes the next two-letter prefix valid, success of the second gives the prefix for the third, and success of the third certifies both full words before and after that swap. The identical prefix in the skipped case needs no change. Thus the comparison is well-defined if there is no failed test.

For each test the multiplicity argument of dense directions §3 still works with partial injections. The retained letters are the distinct formal variables of the word. At a prescribed swap and starting point, choose the remaining retained letters and invert the prefix to recover $x$, even with a repeated letter. At most one extra free letter is needed for either collision pair of equations together for words with four formal variables, and two for $abak$. Thus at most $m^3$ collision records charge a given failure per test. Since the full denominator is $m^6$, this proves (5).

## 4. A neighbourhood inequality

Write $d_a=|N(a)|/m$ and $w(a,X)=|S(a,X)|/m$. By (3) and $w(2w-1)\ge w-1/2$ for $w\ge1/2$, (2) and (5) imply
$$
      \mathbb E_{x,a}\int_{N(a)^3}
                   (w(a,X)-1/2)_+\,d\mu_{xa}(X)=o(1).
$$
The intersection has density at least $d_a-\sum_{u\in X}(1-d_u)$, counting all three coordinates. Restrict to $d_a>1/2$ and weight by $1/d_a\le2$. For the term $(d_a-1/2)/d_a$ use (3) with $S=N(a)$. For the losses use (4), so the $d_a$ cancels. We obtain
$$
     2\mathbb E_a(d_a-1/2)_+^2
       \le 3\mathbb E_a\,m^{-1}\sum_{u\in N(a)}(1-d_u)+o(1)
       = 3\mathbb E_u d_u(1-d_u)+o(1).
$$
If the graph has density $h$, Jensen gives $2(h-1/2)_+^2\le3h(1-h)+o(1)$, yielding $h\le h_*+o(1)$.

Finally take $G$ to consist of pairs with $f_2\ge1/4+\epsilon$. All transpositions have opposite signed path products by the odd signing, on either starting part. Thus the failure assumption follows from [odd row sums (7)](odd-row-sums.md). Off the graph $f_2\le1/4+\epsilon$. Average, then send $\epsilon$ to zero to finish (1).

## 5. Centering the losses gives a bound below ten elevenths

In fact the limiting graph density satisfies
$$
      h\le h_0=\frac{303+4\sqrt{674}}{463}=0.87871714\ldots,
$$
where the operative definition of $h_0$ is the unique root in $[7/8,1]$ of
$$
        (4h-7/2)(2h-1)=49(1-h)^2/64 .                            \tag{6}
$$
In particular this root is strictly below $29/33$, giving a strict asymptotic upper bound below $10/11$ in (1).

Here is the weighted argument. Take a subsequence with graph density tending to a value at least $7/8$, and write $h$ for the current density, $V=\mathbb E(d_a-h)^2$ and $d_0=1/2+3(1-h)$. For short write $\int_{N(a)}$ for **uniform full-denominator** summation over the specified neighbourhood. Use
$$
       d_a-d_0\le \sum_{u\in X}(h-d_u)+(w(a,X)-1/2)_+ .
$$
Integrate on $X\in N(a)^3$. For $d=d_a>1/2$ divide by $d$. For a lower bound on the resulting left side use (3) when $d\ge d_0$, and the upper bound $d^2$ on the triple mass when $d<d_0$. This gives
$$
            (d-d_0)(2d-1)-(1-d)(d_0-d)_+
$$
up to a loss $O(\lambda_{xa})$. For each of the three coordinates, (4) gives an upper density of 1 after the division relative to uniform on the full vertex set, restricted to $N(a)$. For negative integrands we also require a lower bound. Before the division the first marginal on $N(a)$ loses at most $\lambda_{xa}$ in total from the full uniform law, then at most $(1-d)/m$ per vertex from each of the two remaining coordinates falling outside $N(a)$. Thus after division the lower density is $(2d-1)/d$ up to a total error at most $2\lambda_{xa}$. This works for each coordinate. On writing $b(d)=(1-d)/d$ for $d>1/2$ and $b(d)=1$ otherwise, the resulting upper bound per coordinate is
$$
               \int_{N(a)}(h-d_u)+ b(d)\int_{N(a)}(d_u-h)_+
$$
up to that error. For $d\le1/2$ the proposed lower bound on the left equals $d(d-d_0)\le0$ and this proposed upper bound is nonnegative, so no division is needed there.

Average at $x,a$. The positive-part remainder is negligible by §4. The first integral averages to $-V$ by symmetry. For the second, drop the neighbourhood restriction on the positive part and use $\mathbb E b(d)\le2(1-h)$ and $\mathbb E(d_u-h)_+\le\sqrt V/2$. Consequently
$$
       (h-d_0)(2h-1)+2V
        \le -3V+3(1-h)\sqrt V
                       +\mathbb E(1-d)(d_0-d)_+ +o(1).
$$
Since $d_0\le h+o(1)$ on the subsequence, the last expectation is at most $(1-h)\sqrt V/2+V+o(1)$. Hence
$$
        (4h-7/2)(2h-1)\le \tfrac72(1-h)\sqrt V-4V+o(1)
                          \le 49(1-h)^2/64+o(1).
$$
The difference of the two sides of (6) increases strictly on the stated interval and is positive at $29/33$. This proves the claimed improvement. The argument retains the correct subprobability throughout, including after conditioning on the two starting indices.

## 6. Verification boundary

[Lean 4.36.0](OddCollisions.lean) checks the scalar positive-part implication, the signed coefficient estimate after division, the one-sided error at the limiting mean, the centered quadratic calculation and the rational upper bounds $0.909038$ and $10/11$. The five declarations report only propext, Classical.choice and Quot.sound. The collision law, the transfer between signs and graph edges and the graph averages are hand proofs.

[Finite checks](check_odd_collisions.py), seed 1157949, checked 150,784 subset laws and 63,132 ordered collision pairs on 546 boards, including all deletion masks on chosen tables of orders two and three and sampled larger examples. The tests include the lower marginal at each coordinate **in total deficit**, the precise graph-edge multiset of the swaps and failure of at least one test. They do not prove the asymptotic graph inequality.
