# Inverse agreement has upper density at most one sixth

[PROOF, provisional hand proof] Fix three distinct lists $o,a,b$ odd on one board. Use $o$ as the positive diagonal and write $\pi,\sigma$ for the maps from rows to columns of $a,b$. Let
$$
                D=\{x:\sigma\pi x=x\}.
$$
For a full sign Hadamard board of order $m$,
$$
                       |D|\le m/6+10 .                            \tag{1}
$$
Under the exact erased-cross hypotheses of [return cycles §2](return-cycles.md), with all three lists missing $o(m)$ letters and arbitrary completions, uniformly
$$
                       |D|\le m/6+o(m).                          \tag{2}
$$
No second board is used. The tested operation compares two distinct normalized maps after inverting one.

## 1. Two exceptional columns per returning row

Let $A,B$ be the signed matrices on $\pi,\sigma$ and write $e_x$ for a unit **row**. Put
$$
 W=AB,\qquad V=A^\top B^\top,\qquad
 v=\sigma^{-1}\pi^{-1},\qquad z=\sigma^{-1}\pi.
$$
The matrix $V$ acts by $v$ on row indices in the convention $e_x V=\pm e_{v x}$. For a full board $P$, oddness gives
$AP-PA^\top=2(A-I)$ and similarly for $B$. Therefore
$$
             WP-PV=2(W-A+AB^\top-B^\top).
$$
For $x\in D$ skewness relative to the reference gives $e_x W=-e_x$ and $e_x(A+B^\top)=0$. Thus
$$
                  P_x(I+V)=2e_x(I-AB^\top).                      \tag{3}
$$
In the entire matrix formed by the returning rows, any one column is exceptional on the right at most twice. Also for every $x\in D$,
$$
                       z x\ne x,\qquad z x\ne v x.               \tag{4}
$$
The first follows from $\pi x\ne\sigma x$. The second follows since $\pi x=\pi^{-1}x$ would give $\pi(\pi x)=\sigma(\pi x)=x$, again disallowed. Finally $v x\ne x$ on $D$ by [repeated subtables §6](repeated-subtables.md).

In fact
$$
                       z x\notin\{v^2x,v^{-1}x\}.                \tag{5}
$$
Use the following four-letter obstruction. Along $t\to x\to r\to s$ on one matching there cannot be both $r\to x$ and $s\to t$ on the other. The four letters here are distinct. Switch so the three successive signs are positive while the reference remains positive diagonal. By [relative paths §1](relative-paths.md), $P_{tr}=P_{xs}=-1$ and $P_{ts}=1$. Thus $P_{rt}=P_{sx}=1$ and both $P_{rx}$ and $P_{st}$ are negative. This contradicts the comparison at the other matching.

For $z x=v^2x$ we have $\sigma\pi^2 x=\pi^{-1}x$. Take the path on $\pi$ with $t=\pi^{-1}x$, $r=\pi x$, $s=\pi^2 x$. Its middle step is reversed by $\sigma$ and $\sigma s=t$. Consecutive letters cannot agree, the distance-two repetitions were excluded by (4), and $s=t$ would be fixed by $\sigma$. For $z x=v^{-1}x$ we have $\sigma\pi\sigma x=\pi x$. Take the path on $\sigma$ given by
$\pi\sigma x\to\pi x\to x\to\sigma x$.
The middle step is reversed by $\pi$ and $\pi$ takes the last letter to the first. Again the letters are distinct by disjointness and the reversed step. The argument for (5) uses only a bounded set of actual entries.

## 2. Finite proof

We can suppose $|D|>10$. Pick $x\in D$. The cycle of $v$ through $x$ cannot have length two, three or four. On its at most four columns there is a row of $D$ with no exception. The nonzero entries of that row in (3) force the signed cycle to have eigenvalue $-1$. Then $I+V$ on it has a kernel vector with all coordinates nonzero. But row $x$ has precisely one exception on that cycle by (4) and (5), a contradiction by applying (3) to this vector.

For length five, outside at most ten returning rows, (3) on these columns forces the five signs to be proportional to a fixed sign vector. Indeed the restriction belongs to the left $-1$ space of that cycle, of dimension at most one. Project these columns onto that unit direction. Every such returning row contributes five to the squared norm. All other rows contribute at least $1/5$ by the odd number of signs. The total is $m$, so $|D|-10\le m/6$. For a cycle of length at least six take six consecutive columns. At most ten returning rows meet an exception on the five successor columns. In all other returning rows the six signs are proportional to a fixed sign vector by the five equations. Project on this unit direction and use $6(|D|-10)\le m$. This proves (1).

## 3. Partial case

Switch and number at the completed reference, taking positive signs on the added diagonal. The three individual matrix identities hold entrywise outside rows and columns belonging to $o(m)$ letters, since the erased-cross rule is exact. Consequently (3) holds on all but $o(m)$ returning rows and outside a common $o(m)$ set of columns. Indeed only finitely many left and right signed permutations of the error matrices are used. The return sign and (4)–(5) require only finitely many further point tests on the three lists per start. Discard these defective starts too, along with any $v$-fixed starts in $D$, which cost $o(m)$ by repeated subtables §6.

Suppose along a subsequence $|D|/m\to\delta>1/6$. The surviving set still has this limiting fraction. The number of entries of $P$ of magnitude below $1-\eta_m$ is $o(m^2)$ for some $\eta_m\downarrow0$, by the entry cap and the trace-norm assumption. Thus all but $o(m)$ columns have only $o(m)$ such entries, uniformly. Exclude from the surviving starts all whose first six successive columns $x,vx,\ldots,v^5x$ encounter a bad or exceptional column. This costs $o(m)$ by bijectivity. The short-cycle argument applies literally using a row with all relevant magnitudes positive. On five or six columns the unit projections above give lower bounds $5-o(1)$ or $6-o(1)$ on $(\delta-o(1))m$ rows, and in the five-column case $1/5-o(1)$ on all remaining rows except $o(m)$, by rounding to signs.

One cannot assume near-orthogonality at a single prescribed set of columns. Instead choose disjoint column sets greedily among the remaining starts. Each start conflicts with at most thirty-six starts since the first six maps are permutations. Thus we get $\Omega(m)$ orthogonal unit directions on the column side, each with squared image norm at least $(1+c_\delta)m$ for some fixed $c_\delta>0$. This contradicts
$\operatorname{tr}(P^\top P-mI)_+=o(m^2)$. This proves (2). In the setting of [quartet transport §7](quartet-transport.md) it applies to every triple of the high-degree lists after the stated deletions. The proof does not give a new bound on the number of four-entry witnesses without those hypotheses.

## 4. A power relation and a location constraint

The limit in §3 gives more than (2). Take a subsequence on which $|D|/m\to\delta>0$ and all fixed signed cycle frequencies converge. Then there is a fixed $L$ such that
$$
                 5\le L\le 1/\delta,\qquad
           (-AB)^L=I\quad\text{off } o(m)\text{ letters}.          \tag{6}
$$
In fact the limiting lengths of $v$ all divide $L$ and include $L$. Every supported cycle has signed product $+1$ for $-V$. On all but $o(m)$ starts in $D$, writing $l$ for the cycle length of $v$ there,
$$
       z x=v^j x,\qquad \pi^2 x=v^{j-1}x,\qquad 3\le j\le l-2 .    \tag{7}
$$
For $\delta>1/8$ only $L=5,6$ are possible. At $L=5$ the support is exactly $\{1,5\}$ and the exponent $j$ in (7) is three.

Indeed apply flat words to $-W,-V$. On almost all fixed letters of $W$ its sign is negative by the reference comparison, and the two underlying fixed fractions agree since the permutations are conjugate up to inversion. Hence all supported cycles opposite the positive fixed letters of $-W$ must contain frequency one, by (4) of flat words using all frequencies of those fixed letters. The same holds in reverse. This gives the positive cycle products and common largest length. In the finite window use all powers of $-V$ from zero through $L-1$ on a length-$L$ type against the positive fixed rows of $-W$. The projection rank fraction is $1/L$, which proves the upper bound in (6). Alternatively on any occurring length-$L$ column cycle avoiding the exceptional columns, all but $O(L)$ of the surviving returning rows have no exception on it. The orthogonal projection argument of §3 with $L$ columns gives $\delta\le1/L$ and even $\delta\le1/(L+1)$ for odd $L\ge3$.

All but $o(m)$ starts in $D$ have a bounded supported cycle avoiding every defective column. On it $I+V$ has a kernel vector of full support, so (3) forces $z x$ onto the same cycle. Now $z=v\pi^2$ and (4)–(5) give (7), also proving $L\ge5$. For $\delta>1/8$ we have $L<8$, and $L=7$ fails by the odd projection bound. This proves the assertions.

[Finite check](code/check_codex_flat_words.py) tests (3)–(5) at all returning rows of five covers. Small finite examples can have a cycle avoiding $z x$, since a signed cycle without eigenvalue $-1$ is possible before using positive limiting mass. The power conclusion is asymptotic.
