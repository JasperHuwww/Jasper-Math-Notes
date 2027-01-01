# Descending (H) to a coarse partial Latin table

[PROOF, provisional hand proof] The descent below needs (H) itself. It is independent of the stronger comparison input for [substitution](crossing-substitution.md) and of any inverse theorem. No hypothesis relates the two orders.

## 1. Statement

Let $M$ be partial Latin on three $n$-sets, $n\to\infty$, and let $T$ be partial Latin on the three product sets with $m$ fine values over each coarse vertex, $m$ arbitrary. Keep entries of $T$ projecting to $M$. For $e\in M$ let $d_e\in[0,1]$ be the size of its fine table divided by $m^2$. Write $\alpha=n^{-2}\sum_{e\in M}d_e$ and $a=|M|/n^2$. Assume that $T$ has (H) at a prescribed nonempty set of $j$ orientations. There exists a **single** subtable $D\subset M$ having (H) at all these orientations with
$$
  |D|/n^2\ \ge\
    \begin{cases}
       \alpha-o(1),&j=1,2,\\
       n^{-2}\sum_{e\in M}d_e^{3/2}-o(1)
                         \ \ge\ \alpha^{3/2}/\sqrt a-o(1),&j=3 .
    \end{cases}                                                    \tag{1}
$$
Use zero for the ratio when $a=0$. In fact for a fixed number of bounded deterministic edge tests the same $D$ realizes their integrals with weights $d_e$ or $d_e^{3/2}$, respectively, up to $o(n^2)$. In particular it uses only the actual image of the projection. No independence of the fine slice structures at different entries is required.

We use the one-step criterion [one-step signs, Theorem B](one-step-signs.md). At pivot $Z$ it tests $L_T(f,f)=\mathbb E_s b(f f_s)$ for real balanced signs of vanishing box fourth power. A bounded array with vanishing box fourth power also gives $L_T(f,f)=o(1)$ under (H), directly by Cauchy with $W_T h_f$. Deleting entries preserves the criterion. Indeed, at a label this restricts the two axes of the array to subsets. The box fourth power of a real or complex matrix cannot increase under separate row and column restrictions. This follows by summing squared absolute row inner products to restrict rows, and by the column formula for columns. The same proof allows nonnegative weights on the individual variables of the box integral, pointwise ordered from zero upwards. Thus one may first restrict $T$ to the entries projecting into $M$.

## 2. A sampled walk

At a given orientation $i$ and coarse pivot vertex $s$, write $d_{e,i}(t)$ for the fine degree at the $t$th fine value of that vertex divided by $m$. It has mean $d_e$ over $t$. For each $e$ and $i$ choose functions $p_{e,i}(t)\in[0,1]$ with
$$
                p_{e,i}(t)\le L\,d_{e,i}(t)                       \tag{2}
$$
for a fixed $L$. Independently at each coarse pivot choose a uniform fine value $t_s$. Conditionally independently retain each incident coarse entry $e$ with probability $p_{e,i}(t_s)$. Write $D_i$ for the result. We claim that with probability tending to one, simultaneously for all real arrays $|f|,|g|\le1$,
$$
       L_{D_i}(f,g)\le L^4 L_T(f^\uparrow,g^\uparrow)+o(1),        \tag{3}
$$
where the arrows repeat the coarse input on product cells. There is no requirement of injectivity for the fine maps between different fine tables. Each individual fine table has the partial Latin property.

First compare expectations. Write $M_s$ for the coarse matching and identify both its row and its column endpoints with the corresponding arm. At coarse $s$ form the matrix $H$ with entries
$$
             H_{e,e'}=f(x_e,y_{e'})g(x_{e'},y_e).
$$
Use the original denominator $n$ in each variable. At fine label $(s,t)$, the contribution to $L_T$ is exactly the box integral of $H$ with weight $d_{e,i}(t)$ on **each** of its four arm variables. Indeed the fine row choices and fine column choices are independent, and every allowed image has the specified coarse endpoint. This uses the fine matching only to count the available choices. The two row variables and two column variables may name the same arm. For the expected sampled box contribution the weights are $p_{e,i}(t)$, except that a repeated arm incurs its survival probability just once. Such coincidences together cost at most $6/n$. Monotonicity of the weighted box integral now proves (3) in expectation with additive $6/n$. The weighting here is in the integration measure, so the fourfold cost is $L^4$.

## 3. Simultaneity without a net of arrays

On the $n^4$ ordered rectangles the walk of $D_i$ is an average of $n$ independent self-adjoint partial permutation matrices. Subtract the individual expectations, giving independent centred $U_s$ of norm at most two. Let $k=\lceil 5\log(2n)\rceil$. In the trace expansion of the $2k$th power of their sum, a word containing a singleton has zero expectation. The remaining words use at most $k$ names and can be counted above by $n^k k^{2k}$ via a list of $k$ names, allowing repetitions. Each trace has absolute value at most $n^4 2^{2k}$. Hence
$$
       \Pr\left(\left\|n^{-1}\sum_s U_s\right\|>4k/\sqrt n\right)
                                \le n^4 4^{-k}=o(1).
$$
Pair with the two box products $h_f,h_g$, each of normalized $L^2$ norm at most one. This proves (3) with error $6/n+4k/\sqrt n$. The bound survives arbitrary subsequent deletions by monotonicity of the one-step quantity. The use of a walk on **coarse** rectangles makes the probability bound independent of $m$.

## 4. Synchronizing the prescribed axes

Use **independent** samples from §2 for the prescribed orientations. At an entry of density $d=d_e>0$ put
$$
                   p_{e,i}(t)=\min(1,2d_{e,i}(t)/d)
$$
and let $u_i$ be its mean. At $d=0$ use zero. We claim
$$
                   u_i\ge d,\qquad u_i u_j\ge d\quad(i\ne j).      \tag{4}
$$
The first is immediate. For the second let $h_i$ be the fraction of fine vertices at axis $i$ with normalized degree at least $d/2$ and let $l_i$ be the mean degree contribution from the others. Then $h_i\ge d-l_i\ge d/2$, and $u_i=h_i+2l_i/d$. The part of the fine table simultaneously in the two high sets has density at most $h_i h_j$ by pair injectivity. Thus $d\le h_i h_j+l_i+l_j\le u_i u_j$. Multiplying all three two-axis inequalities yields $u_1u_2u_3\ge d^{3/2}$.

Keep the intersection of the sampled subtables. Thin it independently per entry to the desired marginal $d$ for one or two tests and $d^{3/2}$ for three, by (4). At any fixed bounded edge test the sum divided by $n^2$ concentrates around the prescribed mean. Entries not sharing a vertex are independent and there are only $O(n^3)$ ordered pairs sharing any vertex, giving variance $O(1/n)$. This also works for the mass test.

It remains to justify the unbounded factor $2/d$. For each fixed $\eta>0$ apply (3) to the same samples with entries of $d_e<\eta$ excluded. On this part take $L=2/\eta$. The total retained low-density mass is at most $\eta+o(1)$ by the preceding concentration applied also to its indicator. Deleting mass $\beta$ changes any unit-bounded one-step test by at most $4\beta$, using the four possible arm positions. Therefore the realized intersection $D$ can satisfy, at each prescribed axis,
$$
     L_D(f,g)\le (2/\eta)^4 L_T(f^\uparrow,g^\uparrow)
                                  +4\eta+o(1)                      \tag{5}
$$
for every fixed positive rational $\eta$ simultaneously along the sequence. Use a slow diagonal over a finite increasing set of thresholds and the high probability events. Coarse balanced signs lift to balanced signs with the same box power. Apply (5) with $g=f$, let the order grow first and then let $\eta$ decrease. This proves (H) for $D$ by the one-step criterion and completes (1).

## 5. Notices about the scope

For a single orientation one can use $p=d_{e,i}$ directly and $L=1$, without clipping or losing soft constants. For multiple orientations and a positive lower bound on the nonempty $d_e$, use (3) with a fixed factor throughout. No statement of sharpness for the power $3/2$ is made. The intersection used in §4 is permitted to depend on the sampled fine indices, while the tests of (3) may be chosen **after** the final subtable. Independent retention at the **average** fine density in each cell would ignore the correlation between different arms sharing a fine label. That correlation is retained in (3).
