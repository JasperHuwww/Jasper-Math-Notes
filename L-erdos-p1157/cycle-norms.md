# A norm-square obstruction for two odd lists

[PROOF, provisional hand proof] The following strengthens even multiplicity in [odd matching cycles §2](odd-matching-cycles.md). It uses the two given lists on a Hadamard board, without a third list.

## 1. A weighted Pfaffian

Let the board have order $m>4$. Normalize as in odd matching cycles, with the first list the identity, the second list $M$, and consecutive steps in each cycle positive except the closing sign $(-1)^{l-1}$. Write
$$
 K=(M-I)(M+I)^{-1},\qquad W=H-I-K .
$$
The earlier calculation gives $W^\top=-W$, $W=MWM$ and $W^2=-(m-1)I-K^2$. For a frequency $\lambda$ of $M$, let $l_1,\ldots,l_{2s}$ be all cycle lengths supporting it with repetitions. Set
$$
             \beta=m-\frac4{2+\lambda+\bar\lambda}.
$$
Then $\beta>0$ and
$$
       \boxed{\quad\beta^s\prod_{i=1}^{2s} l_i
           =z\bar z\quad\text{for some } z\in\mathbb Q(\lambda).\quad} \tag{1}
$$
In particular when $s$ is odd, $\beta$ itself is a norm. Indeed all lengths occur with even multiplicity, so the length product and $\beta^{s-1}$ are squares of real elements of the field.

To prove (1), choose the column on each supporting cycle with entries $1,\lambda,\ldots,\lambda^{l_i-1}$ and zero elsewhere. Collect them into $F$, and put $D=F^* F=\operatorname{diag}(l_i)$. Here the star denotes conjugate transpose. They span the $\lambda$-space. On it $W^2=-\beta I$ by substitution, and $\beta>0$ by the strictness in odd matching cycles §2. Since $W$ sends this space to the $\bar\lambda$-space, the skew matrix $B=F^\top W F$ satisfies
$$
           W F=\bar F D^{-1} B,\qquad B^* D^{-1}B=\beta D .
$$
Taking determinants gives $|\det B|^2=\beta^{2s}(\det D)^2$. The determinant of the even skew matrix is the square of its Pfaffian, in the same field. Alternatively simultaneous row and column elimination over that field by congruence splits off $2$ by $2$ skew blocks with square determinants, changing the determinant only by a square. Thus $|\operatorname{Pf} B|^2=\beta^s\det D$. Using the unnormalized columns keeps all square roots of lengths out of the field.

## 2. A rational test at length four

If the frequency $\lambda=\exp(\pi\mathrm i/4)$ has multiplicity $2\bmod4$, then
$$
                 m-4+2\sqrt2 = a^2+b^2,\qquad
                   a,b\in\mathbb Q(\sqrt2).                       \tag{2}
$$
Indeed $\mathbb Q(\lambda)=\mathbb Q(\sqrt2,\mathrm i)$, and (1) with odd $s$ gives (2). For any prime $p\equiv3\bmod4$ admitting a nonzero square root of $2$ modulo $p$, other than $2$, it follows that
$$
                    v_p\big((m-4)^2-8\big)
                       \text{ is even}.                           \tag{3}
$$
Here $v_p$ is the usual multiplicity in a nonzero integer. To see the claim, if $p$ divides the integer, choose the sign of the root making $m-4+2t=0\bmod p$. The factor $m-4-2t$ is then a unit. For any required precision $p^k$, lift $t^2=2$ one place at a time by $t\mapsto t+jp^i$ using $2t\ne0\bmod p$. Clear a common integer denominator $d$ from $a,b$ in (2). Substitute $t$ for $\sqrt2$ modulo $p^k$ with $k>2v_p(d)+v_p((m-4)^2-8)$. The right side after clearing has even valuation below $k$ since $-1$ is a nonsquare. The left has valuation $2v_p(d)+v_p((m-4)^2-8)$. This proves (3).

At $m=40$, $(m-4)^2-8=1288$ has valuation one at $7$, and $3^2=2\bmod7$. This rules out $4^{10}$. At $m=24$ one has $20^2-8=392=8\cdot7^2$, so the earlier finite check is still needed at 24.

## 3. Infinite exclusions with two independently signed directions

Suppose $m\equiv4\bmod8$, $m>4$, and two distinct lists in an odd cover have even relative cycles. Then
$$
                  \boxed{m-2\text{ is a sum of two rational squares}.} \tag{4}
$$
In fact the common 2-part of the lengths must be two. If every length were divisible by four then even multiplicity would force $8\mid m$. Write $b_l$ for the number of cycles of length $l$. The frequency $\lambda=\mathrm i$ occurs on every cycle, with total multiplicity
$$
                  \sum_l b_l\equiv \sum_l (l/2)b_l
                                  =m/2\equiv 2\pmod4.
$$
This uses the evenness of each $b_l$ separately. Hence (1) at $\lambda=\mathrm i$ gives (4). In particular all primes $p\equiv3\bmod4$ occur in $m-2$ with even valuation, by clearing denominators and reducing a sum of squares modulo $p$.

Two odd directions, even with independent signs, require all pairs of distinct lists on either tested axis to have even relative cycles by [odd matching cycles §3](odd-matching-cycles.md). Consequently (4) is necessary. It excludes $m=44$ since $m-2=42$, and for example every $m\equiv44\bmod72$ by the same valuation at three. Equivalently, on the full Latin two-colour problem of [quartet equality](quartet-equality.md), at $n=4m$ in this progression the mean real sign rank cap $n/4$ forces an actual monochromatic four-set on at most seven letters. This argument makes no assertion at $m=4$, or about arbitrary two-colourings without the rank hypothesis.

More generally if all lengths have 2-part $2^a$ with $a\ge1$ and $v_2(m)=a+1$, every primitive $2^{a+1}$-st root is supported by every cycle with total multiplicity $2\bmod4$, by the same congruence with $l/2^a$. This gives the corresponding norm condition at that frequency. For $a=2$ the test is precisely §2.

## 4. A single direction at 44 and 68

Even without a second signing, at $m=44,68$ **no odd cover exists**. For either order $m-2$ has valuation one at three, so §3 excludes any even relative length between distinct lists. By [relative order §2](relative-order.md) the lengths for such a pair must all divide the maximum $L$. Here $1<L<13$ since $\pi\sqrt{68}/2<13$. The odd possibilities $3,5,7,9,11$ are prime powers. Their underlying prime would divide $m$ since each length exceeds one. Neither order admits this. The strict upper bound uses $\pi<22/7$ and $68\cdot 11^2<13^2\cdot 7^2$.
