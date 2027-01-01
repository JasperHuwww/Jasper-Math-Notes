# The endpoint type costs one bit across the whole library

[PROOF, provisional hand proof] The following sharpened pin estimate uses the two **directions** of the responses. It is sharp at half on individual letter distributions in partial Latin tables. The averaged application to page keys is a lower bound. Sharpness within that particular class is open here.

## 1. Statement

Use the notation of [letter pin §§1–3](letter-pin.md). For an arbitrary probability distribution $p$ on the matching letters put $d=d_p$, $e=E(p)$, $s=S(p)$, $I=I_p$. The three letters $d,e,s$ here refer to this distribution only. For $d>0$, set
$$
          \pi(x,y,z)=p_x/(nd)\qquad ((x,y,z)\in T).
$$
The endpoint responses to $x$ are $F(x,y)$ and $1-G(x,z)$, in that order. Write $D(y,z)$ for their probability of disagreement at an independent letter of law $p$. Then $\mathbb E_\pi D=e/d$. Let $\beta$ be the total variation distance of the fair mixture of the two $\pi$ endpoint marginals on $Y\sqcup Z$ from uniform on those $2n$ inputs.

For every positive integer $m$,
$$
  \boxed{\quad
     2d\sum_{j=0}^{m-1}\mathbb E_\pi(1-D)^j
       \le 1+I+m h_2(e/d)+h_2(\beta)+m\beta+\sqrt{2m\ln 2}.
       \quad}                                                     \tag{1}
$$
In particular along sequences with $d\to1/2$ and $e\to0$,
$$
              \liminf e(1+I)\ge1/2 .                              \tag{2a}
$$
With $e\to0$ and $(1/2-d)_+(1+I)\to0$ one has
$$
              \liminf s(1+I)\ge1/4 .                              \tag{2b}
$$
The latter assertion holds also when one assumes $I\to\infty$ in place of $e\to0$, keeping the deficit condition. When $e(1+I)\to1/2$ and $e\to0,d\to1/2$, the random variable $I D$ tends to one in $L^1(\pi)$. Both constants in (2) are attained in the limit.

## 2. Directed collisions

Sample a library of independent letters $Q_i$ with law $p$. Take an independent uniform input on $Y\sqcup Z$ and denote its type by $B$ and its first $j$ answers by $R_j$. Write $L_j$ for the ordered library prefix. At fixed $L_j$ and next query, partition these inputs by the word $R_j$. On a nonempty class take
$$
  r=\Pr(B=Y),\qquad t=\Pr(\text{next bit}=1),\qquad
  u=\Pr(B=Y,\ \text{next bit}=1)-rt .
$$
All three probabilities are conditional on this class and the given letters. For an actual edge of the next matching inside this class we need its first endpoint of type $Y$ with bit one, its second of type $Z$ with bit zero. Because this is a matching, the count inside the class divided by its size is at most
$$
       \min(rt,(1-r)(1-t))+u\ \le\ t(1-t)+u .
$$
Indeed when $r\le1-t$ use the first term, otherwise the second. Averaging with the class weights and then over the library gives
$$
   d\mathbb E_\pi (1-D)^j
              \le 2\mathbb E t(1-t)+2\mathbb E u.                  \tag{3}
$$
The factor two converts from the $2n$ inputs to the denominator $n$ on the edges. This is the step that benefits from remembering which endpoint gave each answer. Merely requiring unequal answers would allow both orders in one class.

Two elementary binary inequalities complete the estimate. First $4t(1-t)\le h_2(t)$, with equality only at $0,1/2,1$. Indeed the series for $1-h_2((1+x)/2)$ has terms $x^{2j}/((2j)(2j-1)\ln 2)$ for $j\ge1$ and coefficients summing to one by continuity. Second the divergence in bits of this class's type and answer law from its product of marginals is at least $8u^2/\ln 2$. Group the two cells with deviation $u$ against the other two by log-sum. The mass difference is $2u$, and binary divergence in its first variable has second derivative at least $4/\ln 2$ and zero slope at equality. Zero marginals give $u=0$.

Let $B_j$ be the conditional information of the type and the next answer given $L_{j+1},R_j$. Then $\sum_{j<m} B_j\le1$ by the chain rule, since all the queries are independent of the input and the type has only one bit. Sum twice (3) and apply Cauchy. We find
$$
  2d\sum_{j<m}\mathbb E_\pi(1-D)^j+
        \sum_{j<m}\mathbb E\big(h_2(t)-4t(1-t)\big)
      \le H(R_m\mid L_m)+\sqrt{2m\ln 2}.                          \tag{4}
$$
The expected nonnegative deficit in this formula is computed with the separate classes of each prefix.

## 3. Paying by the information of the two physical endpoints

First use the actual pair law $\pi$, symmetrizing the order as in letter pin. The entropy of the first word given the library is at most $1+I+m h_2(e/d)$. This follows by prediction from the other endpoint's word as in [pin information (4)](pin-information.md). Couple the input of this word to the uniform input of §2 so that they differ with probability $\beta$ by matching their common mass. Append the error bit and the uniform-input word on error. This pays at most $h_2(\beta)+m\beta$ additionally. Substitution in (4) proves (1).

The $Y$ marginal of $\pi$ has density $\sum_x p_x F(x,y)/d$ relative to uniform, and likewise on $Z$. Thus $\beta\le \|Lp\|/(2\sqrt{2}d)$ using the signed degree vector of letter pin and subtracting the correct means before Cauchy. By (3) there
$$
          \|Lp\|^2=2s-e-(d-1/2)\le e+|d-1/2|                     \tag{5}
$$
since $s\le e$. In particular $\beta=o(1)$ in (2a), and $I\to\infty$ by letter pin (1). The left hand side in (1) is bounded below by
$$
        \frac{2d^2}{e}\left(1-(1-e/d)^m\right)
$$
by Jensen. Here $e>0$ whenever $d>0$ by the query repeating the actual letter. Set $m=\lceil C/e\rceil$ at fixed $C>0$. Multiply by $e$, go to the limit inferior and then take $C$ to infinity. This gives (2a). For (2b) use $2s\ge e+d(2d-1)$ by letter pin (4). A positive excess above half can only help and when $e\to0$ it also tends to zero by (5)'s identity and $s\le e$. In the version assuming $I\to\infty$, it suffices to consider subsequences with bounded $s(1+I)$, which imply $e\to0$ by the same inequality.

## 4. Equality information

Suppose $e\to0$, $d\to1/2$, $e I\to1/2$. The random variable $Z_0=ID$ under $\pi$ has mean tending to one. On any weakly convergent subsequence let $Z$ denote a limiting nonnegative random variable. Such subsequences exist by the first moment bound. Then $\mathbb E Z\le1$. In (1) take $m=\lfloor C I\rfloor$ at fixed $C>0$, divide by $I$ and pass to the limit. The functions
$$
         I^{-1}\sum_{j<m}(1-z/I)^j
$$
on $0\le z\le I$ are bounded by $C$ and converge uniformly on compact sets to $\int_0^C\exp(-uz)\,du$. This proves $\mathbb E\int_0^C\exp(-uZ)\,du\le1$. Letting $C$ grow gives $\mathbb E(1/Z)\le1$, with an infinite value at zero. Thus $Z=1$ almost surely by strict convexity. As all subsequential limits are the same, $Z_0\to1$ in probability. Its mean converges as well, giving $L^1$ convergence by taking negative parts first.

For each fixed $C$, the sum of the entropy deficits of (4) through $\lfloor C I\rfloor$ is $o(I)$. Indeed extend the sum to $\lfloor C'I\rfloor$ with $C'>C$. The upper bound after division by $I$ has limit superior at most $\exp(-C')$ by the convergence just proved and the word entropy bound. Let $C'$ grow. In particular at a uniform prefix in that original range the next-bit probability tends in probability to the set $\{0,1/2,1\}$, by compactness.

## 5. Sharpness in one table

Use $n=2^k$ and both endpoint alphabets equal to the binary $k$-cube on separate parts. Take letters $(i,a)$ with $1\le i\le k$ and $a=0,1$, padded to size $n$. The matching contains all $y$ with $y_i=a$, sending each to $z=y+e_i$. This is partial Latin because $y,z$ determine $i$ and then $a$. Use the uniform law on the $2k$ active letters. Each endpoint marginal is uniform. At every edge precisely the two queries with its coordinate distinguish the endpoints, with the original direction giving two occupied pairs and the reverse direction giving two absent pairs. Hence
$$
       d=1/2,\qquad I=k-\log_2 k,\qquad e=1/(2k),\qquad s=1/(4k).
$$
This attains both constants. Conditional on the queried coordinates the next-bit probability is either $1/2$ or a deterministic bit. The overall table density for uniform letters on the padded part is $k/2^k$. This example is for the weighted-letter inequality only.

## 6. Consequence for the three page readings

Let $K\to\infty$ in [letter pages](letter-pages.md), $L_2=\log_2 K$, and suppose $w L_2\to0$. On **each** axis
$$
        \liminf L_2\,\mathbb E_D S(\lambda_D)\ \ge\ 1/1024.         \tag{6}
$$
Indeed fix the output axis and pass to a subsequence with its left side bounded. The degree bound $w$ already gives $d\to1/2$, but the convergence of $b_D$ on that axis does not follow just from its own success bound. We can bypass it. Keep $b_D\ge\epsilon$ at fixed $\epsilon>0$, $n\sum\lambda_D^2\le K L_2$, and $\sum\lambda_D|\delta_x|\le o(1/L_2)$, losing $o(1)$ probability to the last two tests by Markov with a slowly declining tolerance. Under $p=\lambda_D/b_D$, $I_p\le L_2+o(L_2)$ uniformly by letter pin §1. Also $|d_p-1/2|L_2=o(1)$. Therefore $L_2 S(p)\ge1/4-o(1)$ uniformly, or a countersequence would have $S(p)\to0$ and hence $e\to0$, contradicting (2b). Average after multiplying by $b_D^2$. The mean of $b_D^2$ is at least the eighth power of the table density, and discarded keys cost at most $\epsilon^2+o(1)$ in that moment. Let $\epsilon\downarrow0$ to obtain $2^{-8}/4$ as claimed. No concentration of $b_D$ or estimate on the other two success tests is used.
