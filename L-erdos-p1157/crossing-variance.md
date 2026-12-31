# A necessary loss in replacing the labels of a partial Latin table

[PROOF, provisional hand proof] The fixed-loss qualifier in [crossing composition §1](crossing-composition.md) matters. The obstruction below sees only the three pair shadows. It persists if the new labels are chosen without the cycle condition. The small-error scales in this argument concern an additive approximation, not the exclusion of four-sets.

## 1. An additive statistic of the shadows

For real functions $u,v,w$ on three $n$-sets with values in $[-1,1]$ set
$$
     R(T)=n^{-2}\sum_{(x,y,s)\in T}(u_x+v_y+w_s)^2
$$
on a partial Latin table $T$. For any two such tables,
$$
  |R(T)-R(T')|\le 3 n^{-2}\sum_{ij}|F_{ij}(T)\triangle F_{ij}(T')|, \tag{1}
$$
where $F_{ij}$ is the occupied pair shadow and the sum runs over the three unordered pairs. Indeed the summand is the sum over pairs of $(a^2+b^2)/2+2ab$, and each occupied pair occurs exactly once.

Assume $u,v$ have diffuse empirical laws, in the sense that the limiting upper mass of intervals of length $t$ tends to zero as $t\downarrow0$, with a supremum over the interval before taking the limit in $n$. Suppose $R(T)=o(1)$ and $|T|/n^2\ge d>0$. Then (H) fails at the $s$ pivot. If all three laws are diffuse it fails at every pivot. The same holds for any other sequence with the three pair shadows changed on $o(n^2)$ pairs in total.

## 2. A small-box input with a large return

Write $\mathrm e(t)=\exp(2\pi i t)$ and $f(x,y)=\mathrm e(Lu_xv_y)$, for a real parameter $L$. Its alternating four-corner product is
$$
       h_f(x,x',y,y')=\mathrm e\big(L(u_x-u_{x'})(v_y-v_{y'})\big).
$$
Averaging $b(f)=\mathbb E h_f\ge0$ over uniform $L\in[0,H]$ gives, for any $a>0$, an upper bound
$$
  \Pr(|u_x-u_{x'}|\le a)+\Pr(|v_y-v_{y'}|\le a)+{1\over\pi Ha^2}.   \tag{2}
$$
This follows by integrating the character off the two small-difference events. Thus for any $H\to\infty$ some $L\le H$ gives $b(f)=o(1)$.

Use the simultaneous matching operator $W$ of [one-step signs](one-step-signs.md). At label $s$ its move takes the two rows to their matched columns and the two columns to their matched rows. The move is defined on a fraction $(d_s/n)^4$ of the ordered rectangles, where $d_s$ is the matching size. On a defined move the differences of the two new $u$ values equal the negative difference of the original $v$ values up to the two incident additive errors, and conversely. Since every difference is bounded by two, the change in the product of differences is at most twice the sum of the four absolute errors. Each incident error with the domain indicator included has mean at most $\sqrt{R(T)}$ over the rectangles and labels by partial injectivity. Consequently
$$
  \|W h_f\|_2\ \ge\ {\rm Re}\langle h_f,W h_f\rangle
       \ \ge\ \mathbb E_s(d_s/n)^4-16\pi |L|\sqrt{R(T)}
       \ \ge\ d^4-16\pi |L|\sqrt{R(T)} .                           \tag{3}
$$
Choose $H\to\infty$ slowly so that $H\sqrt{R(T)}\to0$. Together (2) and (3) contradict (H) directly. These estimates also give a finite tradeoff between the input box threshold and the allowed shadow error. They require no inverse theorem.

## 3. The lower triangular example

Take $T_n=\{(x,y,s):0\le x,y,s<n,\ x+y=s\}$ over the integers. With $(u_x,v_y,w_s)=(x/n,y/n,-s/n)$ all three laws are diffuse and $R(T_n)=0$. Any partial Latin $A$ with its three shadows contained in those of $T_n$ and $|A|\ge |T_n|-\epsilon n^2$ satisfies $R(A)\le9\epsilon$. Hence the occupied output of a near-complete cycle packing cannot satisfy (H) as $\epsilon\to0$. This disproves the vanishing-loss extension of [crossing composition §1](crossing-composition.md) for arbitrary partial inputs, including any method preserving all three shadows to that accuracy. At zero loss the only output with those shadows is $T_n$ itself, by (1).

In fact if $\epsilon=o(1)$ and $A$ has those shadow inclusions, all but $o(n^2)$ of its triples must lie in an $o(n)$-width strip around the sum equation. Thus its labels have a short description even with the table otherwise unknown. This does not imply the same statement for matchings with only one or two shadows prescribed.

The triangular inputs contain many witnesses. For example take a central interval of $\Omega(n)$ labels and pairs of row indices both smaller than $n/8$, with distinct indices. The two crossed sums remain in range if the labels lie between $n/3$ and $2n/3$. Thus §3 gives no sparse counterexample. In particular it leaves open an improvement on a sequence assumed free.
