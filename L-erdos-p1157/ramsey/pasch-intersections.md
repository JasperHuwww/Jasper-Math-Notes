# A forced proper subsystem at partial Pasch saturation

[PROOF, provisional hand proof using the preceding inputs] Consider the hypothetical partial-system failure sequence at $8/39$ of [Pasch inheritance](pasch-inheritance.md), with all blocks coloured in a fixed palette. The complete systems produced there can be required to have a subset of positive relative size on which the induced system is itself nearly complete and at $5/26$ saturation. More precisely, for an absolute $\eta>0$ the relative sizes along a subsequence tend to a number in
$$
          [1/324,\ \rho-\eta],\qquad
          \rho=\frac{951-\sqrt{951^2-4\cdot1025\cdot219}}{2050}
                       =0.42457\ldots .                           \tag{1}
$$
In addition only $o(m^3)$ Pasches in the completed system have an opposite pair inside this subset and any point outside it, where $m$ is the completed order. Section 6 below improves $\rho$ to $0.40616375078\ldots$ before the strict gap. The subset is an approximate subsystem. We do not claim exact containment of a proper Steiner subsystem after editing. This is a necessary condition, not an existence assertion.

## 1. An outside-angle inequality

Let $S$ be any subset in a linear triple system, and form $Q$ on its complement with the pairs covered by blocks lying entirely outside $S$. Let $\tau_Q$ count unordered triangles of this graph apart from the outside blocks themselves. Let $A$ count unordered intersecting pairs of outside blocks. Let $p_i$ for $i=0,1$ count good Pasches with exactly $i$ points in $S$, using goodness in the entire system as in [Fano roots §5](fano-roots.md). Then
$$
                       p_0+p_1\le A-\tfrac5{12}\tau_Q .            \tag{2}
$$

Any pair of intersecting blocks occurs in at most one good Pasch. In the graph outside the first block, two such Pasches would give two triangles sharing the edge representing the second, making a diamond. Zero-inside Pasches consume six outside angles, and one-inside Pasches one apiece, giving $6p_0+p_1\le A$.

Consider a non-block triangle on $t,a,b$ of $Q$. At $t$ consider the angle of the two blocks through $ta,tb$. If used by a one-inside Pasch, these are its two blocks avoiding $S$. The two other blocks both use the sole point of $S$ in the Pasch. Consequently $a,b$ cannot lie together in one of them since $a*b$ is outside. Thus $a,b$ are opposite in that Pasch and $a*(b*t)=b*(a*t)$ holds. Two such used angles in the triangle would give all three bracketing equalities, placing the very Pasches in a six-line copy, contrary to goodness. At least two of the three angles must therefore be unused by the one-inside family. Each angle occurs in at most four triangles with its centre as the named angle vertex, by choosing the other point on each block. Hence $2\tau_Q\le4(A-p_1)$. Weighting the first bound by $1/6$ and this last bound by $5/6$ gives (2).

## 2. A forbidden interval for two nested restrictions

Take a sequence of orders $m$ in which almost all pairs are covered, $24P/m^3\to5/26$ and the whole-host monochromatic count is subcubic for a fixed palette. Suppose $S$ has $|S|/m\to a\in(0,1)$, covers almost all pairs internally and has only $o(m^3)$ Pasches with an opposite pair inside $S$ and another point outside. Then $a\le\rho-\eta$.

There are $o(m^2)$ blocks with exactly two points inside. Discard these and the $o(m^3)$ Pasches they affect. Count the good Pasches in the original host, with the same negligible exclusions. The whole-host number of bad Pasches is $o(m^3)$ by Fano roots §§1,5. If more than one point lies inside $S$, then apart from the stated exceptional Pasches an inside pair belongs to a common block of the Pasch. That block must be inside. One more inside point forces the entire Pasch inside by the three other blocks. Thus the remaining inside counts are $0,1,3,6$ and in the three-inside case the three points form a block.

The six-inside count is $(5/624)a^3m^3+o(m^3)$ by [Pasch inheritance §3](pasch-inheritance.md). Each three-inside Pasch uses one inside block and three outside vertices on a triangle in its block graph. These triangles are vertex-disjoint at that block by goodness. Thus there are at most $a^2(1-a)m^3/18+o(m^3)$ such Pasches.

Each typical outside point is on $(1/2+o(1))m$ blocks, of which $(a+o(1))m$ meet $S$ by counting the covered pairs going into $S$. All but $o(m)$ outside points are typical by averaging. This forces $a\le1/2$, and the outside angle count is
$$
              A=(1-a)(1-2a)^2m^3/8+o(m^3).
$$
By (2) we have
$$
  \frac5{624}(1+a+a^2)
      \le \frac{a^2}{18}+\frac{(1-2a)^2}{8}
                -\limsup\frac{5\tau_Q}{12(1-a)m^3}.               \tag{3}
$$
Ignoring the last term gives $1025a^2-951a+219\ge0$. At $a=1/2$ this polynomial is $-1/4$, so $a\le\rho$. Now $1-2a$ is bounded below, giving a uniform positive quadratic count of outside blocks. They form edge-disjoint triangles in $Q$. By triangle removal, for example [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on three copies of the vertex set, $\tau_Q\gg m^3$ with an absolute constant. This gives a strict uniform gap in (3) and hence the asserted $\eta$.

## 3. Spectral separation of the hole neighbourhoods

Return to the partial sequence of order $n$ and the graph $H$ of uncovered pairs. Its normalized degrees are $1/9+o(1)$ apart from $o(n)$ vertices, and it has $o(n^3)$ triangles by [missing incidences (12)](missing-incidences.md). Delete the edges at the exceptional vertices for this paragraph, writing $H'$ for the remaining adjacency matrix, and set $B=9H'/n$. Let $\lambda_i$ be its real eigenvalues. We have
$$
           \|B\|_{\rm op}\le1+o(1),\qquad
           \sum_i\lambda_i^2=9+o(1),\qquad
           \sum_i\lambda_i^3=o(1).
$$
Use the maximum row sum for the first bound, then count ordered edges and triangles for the traces. We claim
$$
                            \sum_i\lambda_i^4\le 17/2+o(1).         \tag{4}
$$
Rescale all eigenvalues down by at most a factor $1+o(1)$ to lie in $[-1,1]$. At least one sign class has sum of squares at most $9/2+o(1)$. Convexity of $x^{3/2}$ on $[0,1]$ gives sum of absolute cubes at most $4+(1/2)^{3/2}+o(1)$ on that class. In detail moving mass between any two fractional squares towards the endpoints without changing their sum cannot lower the convex sum. The near-zero signed trace of order three gives the same upper bound for the other sign. Apply the same argument to the absolute cubes with exponent $4/3$ on each sign, giving at most $4+1/4+o(1)$ per sign in fourth powers. This proves (4).

Write $w_{ij}=9|N_{H'}(i)\cap N_{H'}(j)|/n$. Then $\mathbb E w_{ij}=1/9+o(1)$, by the degree second moment, and $\mathbb E w_{ij}^2=\operatorname{tr} B^4/81$. In particular
$$
                       \mathbb E w_{ij}(1-w_{ij})\ge1/162-o(1).
$$
Outside the interval $[1/324,1-1/324]$ the integrand is at most $1/324$ and everywhere it is at most $1/4$. Thus at least a fraction $1/81-o(1)$ of all ordered pairs have overlap in that interval. For two retained vertices the original overlap differs by $o(1)$ uniformly, since only exceptional vertices leave their neighbourhoods. In particular this rules out modelling all neighbourhoods by disjoint or coincident classes.

## 4. Assembling the two restrictions

Choose typical $i,j$ among these pairs, such that both $U=N_H(i)$ and $V=N_H(j)$ obey parts 1–2 of [missing incidences §8](missing-incidences.md) with vanishing errors. This is possible on all but $o(n^2)$ pairs with slow tolerances. Put $S=U\cap V$ and take a subsequence so that $|S|/|U|\to a$. The overlap interval ensures $a\in[1/324,1-1/324]$. Both $U$ and $S$ induce nearly complete systems at $5/26$ by [Pasch inheritance §§2–3](pasch-inheritance.md). A Pasch inside $U$ with an opposite pair in $S$ and another point in $U\setminus S$ has that point outside $V$. Part 2 of the cited neighbourhood result for $V$ makes their number $o(n^3)$.

Apply §2 within $U$ to get (1). Complete the restriction to $U$ by [Pasch inheritance §§4–5](pasch-inheritance.md). The trimmed points change the sizes by $o(n)$, and the changed blocks affect only $o(n^3)$ Pasches. The intersection with the surviving vertices therefore still gives an almost complete restriction with the asserted conditions at the limiting proportion $a$.


## 5. Checks

[DATA] [Finite checker](check_pasch_intersections.py) inspected 2,736 subsets, 59,800 outside angles and 56,955 outside non-block triangles. It found 1,338 triangles with an angle used by a one-inside good Pasch and none with two such angles. It also checked the trace and overlap normalizations on 15 regular triangle-free examples. These examples do not test the existence of a system satisfying the asymptotic equality conditions.

## 6. A stronger cutoff from the free triples

[PROOF, provisional] The interval in (1) can be tightened by replacing $\rho$ there by
$$
          \rho_1=\frac{743-\sqrt{6293}}{1634}=0.40616375078\ldots
                                                                  \tag{5}
$$
with a possibly different absolute $\eta>0$. This proof also works in a nearly complete host without editing. It only uses the no-reverse-arrow part of [Pasch orientations §2](pasch-orientations.md).

For the finite comparison take all good Pasches in any linear triple system. Keep $p_0,p_1,A,\tau_Q$ from §1 and write $p_3$ for the number with exactly three inside points **forming a block of the Pasch**. Let $D$ count non-block triples with exactly two inside points. Let $h$ count the exterior opposite pairs of the one-inside Pasches whose product lies in $S$, and $e$ the ones with no product, with multiplicity throughout. Each one-inside Pasch has two exterior opposite pairs. Let $F_2$ count free triples with exactly two points in $S$. We have
$$
       h\le F_2+3n_3,\qquad  F_2+9p_3\le D,\qquad
                   4p_0+2p_1-h-e\le\tau_Q.                      \tag{6}
$$

For the first bound consider an exterior opposite pair $s,t$ counted in $h$, with $x=s*t\in S$, and let $y$ be the sole inside point of the Pasch. The flag at $\{s,t,x\}$ with outside point $y$ has the selected square on $s,t$ and no selected triangle. Its product $x$ is outside the six points of the Pasch. Unless the flag has three selected squares, at least one of the pairs $s,x$ and $t,x$ is absent from its square graph. If $s,x$ is absent, use $\{s,x,y\}$, otherwise use $\{t,x,y\}$. This triple is free and the arrow $y\to x$ occurs. The free-triple and no-reverse-arrow checks of Pasch orientations §2 apply here even with holes. For freeness one needs only the block at this one flag. To exclude a reverse arrow one only needs the second flag if such an arrow exists, and both flags then exist. In a chosen triple the outside-of-$S$ point is unique and the direction between the two inside points is therefore unambiguous. From these data one recovers the block, the square pair and its square vertex, hence the whole original Pasch. At each exceptional flag at most three pairs are charged. This proves the first inequality.

Each of the $p_3$ Pasches makes nine distinct two-inside triples nonfree by choosing two points of its inside block and one of the three exterior points. Use disjointness for good Pasches for the second inequality. Every zero-inside Pasch supplies four distinct mates to $\tau_Q$. Each exterior opposite pair of a one-inside Pasch with exterior product gives another non-block triangle. Take the pair and the common point of the two exterior blocks of that Pasch. These are three exterior points and the other two pairs are covered by those exterior blocks. Again all the charged triples are distinct by goodness. This proves (6).

In particular, using the two separate estimates of §1,
$$
\begin{aligned}
 9(p_0+p_1+p_3)
  &\le D+3n_3+e+\tau_Q+5p_0+7p_1\\
  &\le D+3n_3+e+7A-\tfrac{25}{12}\tau_Q .                        \tag{7}
\end{aligned}
$$
Indeed $5p_0+7p_1=(5/6)(6p_0+p_1)+(37/6)p_1$.

Under the hypotheses of §2, $e=o(m^3)$ since a missing pair costs at most $m$ Pasches, and $n_3=o(m^3)$ by the local triangle input. The counts in (7) are on the original system, so no change of the selected family is needed. The classification and heredity of §2 give $(p_0+p_1+p_3)/m^3\to(5/624)(1-a^3)$, while $D/m^3\to a^2(1-a)/2$. Dividing (7) by $(1-a)m^3$ gives
$$
 \frac{817a^2-743a+167}{208}
  \ \ge\ \frac{25}{12}\limsup\frac{\tau_Q}{(1-a)m^3}.
                                                                  \tag{8}
$$
The polynomial in the numerator is negative at $1/2$. As before $a\le1/2$ and the smaller root first gives $a\le\rho_1$. Triangle removal gives a uniform positive lower bound on the right, proving the strict improvement in (5).

[DATA] The same [checker](check_pasch_intersections.py) verifies the three finite comparisons in (6) and their combination (7). The tests included 460 pairs charged to $h$, 1,222 missing pairs with multiplicity, 322 three-inside Pasches of the indicated type and 151,666 free two-inside triples. Counts aggregate across the 2,736 subsets of §5.
