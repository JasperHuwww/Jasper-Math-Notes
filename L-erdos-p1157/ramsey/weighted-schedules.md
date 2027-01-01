# Unequal point frequencies and a median formula

[Local hand arguments and finite checks, provisional.] Use [quotient schedules §§1–2](quotient-schedules.md). The host is the three-tag lift of the binary projective Steiner system with $N=3(2^d-1)$ actual points. Count monochromatic unordered seven-point nonsails $B$ under four colours, without a sail constraint. The upper constructions impose $\Delta_2=o(1)$ on the pair signs of the prescribed tables. Their choices precede the final independent relabellings. The fixed designation case allows arbitrary preassigned positions. The table gives upper bounds on the limiting $B/N^2$ attainable with high probability.

| Relabelling | Upper bound | Approximate |
|---|---:|---:|
| Uniform translations | $(31-45u+30u^2-4u^3)/648$, $u=(5-\sqrt{10})/2$ | .01832905 |
| Uniform permutation at any preassigned position | $215/8748$ | .02457705 |
| Uniform permutation, jointly chosen position | $(63-81v+39v^2+13v^3)/1296$, $v=\sqrt{40/13}-1$ | .02289407 |

These improve each of [balanced schedules §6](balanced-schedules.md). None is claimed optimal in the full program. The fixed designation and free designation rows have different quantifiers.

## 1. Conditional median at a given pair

Use the reduced point data $(a,s,f,B_x)$ of [quotient variation §1](quotient-variation.md), where $a$ is the intrafibre colour, $s$ the chart bit and the four omissions are $f+B_x c$. Fix a line of three different quotient positions and take independent letters from their point laws. Price in units of **six times** expected local nonsails. There is a common baseline
$$
          C_0=9+\sum_{ij:a_i=a_j}\big(5-2\,1_{a_i=o}\big),
$$
summing over unordered pairs. Here $o$ is the unique owner, i.e. the colour with zero omission sum. If $z$ is designated, write $x,y$ for the other positions, $S$ for the surviving sign and
$$
       X_{xy}=\sum_c (4\,1_{c=o}-1)(-1)^{(s_x+s_y)1_{c\ge2}}
                  \left(m_c+1_{a_x=a_y=c}\right)
$$
where $m_c$ counts all three intrafibre roles of colour $c$. The cost is $C_0+S X_{xy}$ by [sign schedule (2)](sign-schedule.md). In particular $X_{xy}$ does not use $s_z$.

In the worst designation program condition on the **two endpoint letters** and on $z$ being designated. The third law is unchanged by the designation constraint. For $X=X_{xy}$ the exact minimum of $\mathbb E[SX]$ under $\mathbb E S=0$ is
$$
                  -\min_{h\in\mathbb R}\mathbb E|X-h|.             \tag{1}
$$
Indeed subtracting any $h$ gives the corresponding lower bound. At a median put sign $+1$ below and $-1$ above, splitting ties to give each sign probability $1/2$. This attains the bound. There are no constraints coupling these signs for different choices of the designated point, since only one pair survives. Average the savings over the three choices. This does not optimize the free designation program, where designation probabilities may vary with the triple.

## 2. A finite list of candidate point probabilities, independent of dimension

In the worst designation program $L_k$ is rational and has a finite exact optimization with point probability denominators bounded by $32^{16}$ for every $k$. This statement is specific to the worst designation program.

First choose the support data in the normal form of quotient variation. At each nonzero position there are at most 32 possible triples $(a,f,B_x)$ since at most two matrices occur. At a fixed position, vary only the conditional chart bit keeping the law of these triples. When this position is the third role in (1), the cost is unchanged because that chart bit is unused. As an endpoint it enters an average over its choices of a fixed optimized conditional cost, since the *other* position supplying the median distribution is distinct. Thus the dependence on these chart-bit probabilities is affine. Choose one supported bit per triple, without increasing the objective. Apply successively at every position. This only shrinks supports and preserves the common completion.

For a fixed list of $m\le32$ remaining letters, split its probability simplex by the hyperplanes
$$
                       \sum_{i\in I}\pi_i=1/2\qquad (I\subseteq[m]).
$$
On any closed resulting cell the optimized objective is affine in these masses with the other laws fixed. Indeed each conditional median uses a fixed ordering of the letters by $X$ and the crossing of $1/2$ by its cumulative probabilities. The same choice remains valid on the closure, including ties. All uses as an endpoint are already affine. Thus from a global optimum move each position in turn to a vertex of its cell, reoptimizing the signs after each change. The optimum is unchanged.

At a vertex take $m$ independent tight equations, using zero coordinates, the mass sum, and the half-mass conditions written as a signed sum equal to zero. This integer system has integral right side and determinant of absolute value at most $m^{m/2}$ by the row norms. Cramer's rule gives a single denominator at most $32^{16}$ per position. These denominators need not agree across positions. This gives fixed finite candidate lists without needing the rounding term of quotient schedules §6. The bound is large and no exhaustive computation at that scale is claimed.

## 3. A one-parameter family

At each actual base point independently choose one of four letters. The intrafibre colour is its index. Set
$$
 \pi=\tfrac12(1-t,t,t,1-t),\quad
 s=(1,0,1,0),\quad f=(1,2,1,2),\quad B_x=I,\qquad 1/2\le t\le1.
$$
Every combination of the letters is legal by (1) of quotient variation. The owner is the binary sum of the offsets. Optimize only the conditional option law with endpoint centering. The exact mean prices in the same order as the initial table are
$$
 \frac{31-45t+30t^2-4t^3}{2},\qquad
 16-20t+\frac{25}2t^2,\qquad
 \frac{63-81t+39t^2+13t^3}{4}.                                    \tag{2}
$$
The minimum parameters are $u,4/5,v$, respectively, by differentiation. The middle price has minimum eight, giving $2/81$ before the further improvement of §4. In all cases divide (2) by $324$ to get the coefficient in $B/N^2$.

Here are finite certificates for (2). Index the ten coordinates by
$$
 00,\ 01,\ 02,\ 03,\ 11,\ 12,\ 13,\ 22,\ 23,\ 33 .
$$
Each coordinate sums the reference pair signs over position pairs of the given unordered colour type. Call this vector $Z$. In each row use the corresponding dual vector
$$
\begin{split}
 &(-6,-1,-3,1,-4,-1,-3,-4,1,-4),\\
 &(-4,-3,-3,-1,-4,-5,-3,-4,3,-4),\\
 &(-4,-1,-3,-1,0,-1,-3,2,1,-4).
\end{split}
$$
The conditional pair equations imply zero mean $Z$. Minimize the sixfold cost minus the dot product with $Z$ at each ordered triple. In the middle row put the designated role last. The [checker](check_weighted_schedule.py) computes every price from the nine-point block enumeration and verifies the expectations of the reduced minima against (2) at five parameters. These are cubic identities, so four distinct parameters suffice.

For the other direction the checker specifies two arrays of twenty words in lexicographic sorted triple order. Each character denotes a uniformly sampled option from that word, with multiplicity. For translations use the order $(+++),(+--),(-+-),(--+)$, writing signs in the order of the opposite roles. At $022$ and $113$ instead put $1/(2t)$ on $(+++)$ and the remaining mass on $(+--)$ and $(--+)$ respectively. For free designation list roles in increasing order and at each role use negative then positive. Carry the option back to the original order by the stable sorting permutation. The checker verifies support on minimizing options and the 48 ordered endpoint equations. After multiplication by $t$ each such equation has degree at most two, so the checks cover the whole interval. Nonnegativity is immediate. In the preassigned case the mass forced to either sign by strict minimization never exceeds half, checked at both endpoints of the interval since these masses are affine. Split ties as in §1. For a fixed preassigned position put it last. No symmetry of the assignment across lines is needed.

## 4. A six-letter example for every preassigned designation

Use the same charts, with $B_x=I$ or $T$, where $T$ exchanges 2 and 3. Encode a point letter by $a+4f+16\,1_{B_x=T}+32s$. Use the uniform distribution on the following list with repetitions
$$
           (7,7,7,7,45,45,45,45,22,4,46,56).
$$
Every triple is legal because its matrix sum is $I$ or $T$, both fixing 1. With the designated role last, at each of the $12^2$ ordered endpoint pairs sort the twelve possible third positions by $X_{xy}$. Use sign $+1$ on the first six and $-1$ on the remaining six. Split any repeated copies of one letter probabilistically if necessary. Thus the sign mean conditional on the endpoints is exactly zero, also for the coarser six-letter interpretation. The checker evaluates both signs directly in every case. The sum of sixfold prices on $12^3$ triples is $13760$, hence the coefficient $13760/(324\cdot12^3)=215/8748$. The [search](search_median.cpp) is unnecessary for verification.

For all these examples, choose independent line seeds given the points. The four-corner argument of quotient schedules §5 gives ordinary cut control, and bounded differences give the required average local cost. Fix a realization with both properties. The initial table can realize the selected option, and the independent final translations or permutations give concentration. The exact partition rule excludes transversal-only nonsails by injective additive labels. This proves the upper assertions without the structural approximation needed for the converse finite optimizations.
