# Without regular degrees the sign loss is of order three halves

[PROOF, provisional hand proof] We use the ordinary unweighted sign statistic. An exceptional vertex may have arbitrarily small degree. Deleting its incident entries without accounting for the new shadow edges can lose a first-order term. The proof pairs the loss on a low vertex with a gain at the opposite pair.

## 1. Statement

Let $\beta=1/2$ for arbitrary partial Latin tables with subcubic counts of four-entry sets on at most seven letters, and $\beta=1$ for arbitrary partial Latin tables without a count assumption. Use order $n$ on each part. Take fixed limiting density $d=\beta(1-v)$, where $v>0$ is small. Allow $o(n^2)$ exceptions to the real sign rule on actual entries, as in [exact signs](exact-half-signs.md). Write $p$ for the **unweighted** positive proportion on loose triangles. No regularity or minimum degree is required. Then
$$
          \inf\liminf p=\tfrac14-\Theta(v^{3/2}).                  \tag{1}
$$
This holds also for the six-vertex parity test alone. In particular the regular upper examples for the size of the loss, of order $v^2$, miss the order in this problem. Neither example proves scarcity of actual fourth entries below the cubic scale.

Use finite ambient probability measures $\mu_X,\mu_Y,\mu_Z$, and an actual nonnegative triple measure of mass $1-v$ with signs of product one. Each pair density $P,Q,R$ relative to the ambient products is bounded by one. Signed densities $A,B,C$ include the conditional mean of the corresponding sign. The statistic is
$$
       T_+=(D+\int ABC)/2,\qquad D=\int PQR\ge1-3v.
$$
Independent queries use the ambient measures. Equivalently a present pair is sampled with its actual distribution of owners and signs, independently at each queried pair. We will show
$$
                         T_+-D/4\ge -O(v^{3/2}).                  \tag{2}
$$

To transfer, use finite common partitions of the physical vertex classes in **uniform** measures preserving the unsigned and signed triangle counts up to arbitrary fixed errors, as in [exact signs §5](exact-half-signs.md). Divide actual mass by $\beta n^2$ before compression. The six kernels are bounded by $1/\beta$ in absolute value, and limiting unsigned block averages are at most one by [half cap §1](half-cap.md) or by uniqueness. A sign exception can be repaired on one edge without changing any other entry. The denominator remains bounded below, and actual triangles are negligible in it. Thus (2) passes to limiting physical proportions.

## 2. A local bound at a vertex of unrestricted degree

Let $H$ be **any** sign matrix with four rows. Take any probability on $(j,k,a,c)$ with $a,c$ signs and
$$
                            a H(j,k)c=1 .
$$
Use two independent samples, marked by primes for the second one. Then
$$
                    \Pr[aH(j,k')c'=1]\ge1/4 .                   \tag{3}
$$
More generally the reciprocal of the number of rows works for at least four rows.

For a finite matrix let $M_{st}$ be the positive indicator in (3) on the permitted types. Minimize $p^\top M p$ on the probability simplex, taking a minimizer of smallest support. At every supported type the sum of incoming and outgoing probabilities is twice the minimum, by the first variation in the simplex. If the minimum were below $1/4$, opposite signs $a$ at the same row could not both occur, as their outgoing probabilities sum to one. Two types with the same signed row have identical outgoing rows. Moving mass between them changes the quadratic form affinely, so only one can occur by minimality of support. This leaves at most four types. Since the diagonal is positive, their squared probabilities sum to at least $1/4$, a contradiction. This proof includes columns with repeated patterns.

## 3. Good vertices and a linear sign penalty

Assume $T_+\le D/4$. The degree of $x$ is the common row integral of its two incident pair densities. Call a vertex low if its degree is below $1-\tau$, for a small fixed $\tau>0$ to be chosen. The low masses on each part are at most $v/\tau$. Write $X_0,Y_0,Z_0$ for the other vertices and keep only actual triples inside these sets for now. Use subscript zero for the resulting kernels, extended by zero to the full ambient spaces. Their mass deficit is
$$
                              v_0\le v+3v/\tau.
$$
The new degrees on good vertices are at least $1-\tau-2v/\tau$, by the pair caps. Both triple integrals have changed by $O_\tau(v)$.

Take the canonical four-class sign matrix $H(i,j)=(-1)^{[i,j]+1_{j\ne0}}$ and minimize the sum $e$ of actual pair mismatch masses in the retained measure over class labels and vertex gauges, absorbing the latter. Assign low vertices arbitrary labels. Then $e=o(1)$ as $v\to0$, and the three label laws in ambient measure tend to uniform. Indeed in the **normalized actual marginals** of the retained triples the relative densities are uniformly bounded, and differ from one in mean absolute value by $O_\tau(v)$ since the normalized marginals differ from the ambient measures by $O_\tau(v)$ in total variation. On the good sets the change of measure multiplies each integrand in the normalized traces by factors bounded above and differing from one in $L^1$ by $O_\tau(v)$. The squared signed norms are at most $1+o(1)$ by the relative density bounds and convergence in $L^1$. Thus the qualitative proof of [exact signs §2](exact-half-signs.md) applies, including the rank-four argument for every minimizer. To see the normalized trace comparison explicitly, if the three retained degrees are $d_x,d_y,d_z$, the trace integrand against the original product becomes $A_0 B_0 C_0/(d_xd_yd_z)$ on good vertices, and zero elsewhere.

Writing $p_X,p_Y,p_Z$ for the three ambient label laws, we have
$$
                  \max_X\|p_X-\mathbf u\|_1=O(v_0+e).             \tag{4}
$$
Indeed at each first label $i$, the other two label laws on actual retained triples agree after translation by $i$ up to the incompatibility mass. The pair measures are within mass $v_0$ of ambient products. Divide by the first class mass, bounded away from zero, and average equally over all translations.

We also have, with $I=1_{i+j+k=0}$,
$$
                        T_{+,0}\ge\int I P_0 Q_0 R_0+c e           \tag{5}
$$
for an absolute $c>0$. Here are the details of uniformity in the cutoff. Follow [exact signs §3](exact-half-signs.md) on the good vertices, using exceptional vertices where the integrated incident mismatch exceeds a small fixed $\xi$. With no exceptional vertices the linear coefficients in the trace difference are at least $1/2-O(\tau)-o(1)$ by the good degree bounds and (4). The higher terms cost $O(\xi)$ times the ordinary pair error. Choose $\xi$ first. At one exceptional vertex the two four-component row averages in that proof have denominators $1/4+O(\tau)+o(1)$. Local minimality implies that their distance from each of the eight minimizing corners is bounded below in terms of $\xi$ alone, since each denominator is at most one. Hence there is a fixed positive gap in the uniform four-by-four bilinear test. The changes from the denominators are $O(\tau)+o(1)$ and the opposite actual pair kernel differs from its ideal sign in $L^1$ by $O(v_0+e)$. Choose $\tau$ sufficiently small in terms of $\xi$, then send $v$ to zero. Two exceptional vertices cost $O_\xi(e^2)$. This proves (5). In what follows $\tau$ is fixed.

## 4. Deficits without constant degrees

Write $W_{XY}=1-P_0$ and cyclically. The two incident deficit degrees $w_x$ at every vertex are equal, and $\int w_x=v_0$. Expand $\int (I-1/4)P_0Q_0R_0$. The constant term is $O((v_0+e)^3)$ by (4) and cancellation of all lower centered powers of the label biases. Each linear term is $O(v_0(v_0+e))$ by integrating over the opposite vertex.

The quadratic term at $x$ is the inner product of the two centered deficit vectors
$$
    r_x(j)=\int_{Y_j}W_{XY}-w_x/4,\qquad
    r'_x(j)=\int_{Z_{i+j}}W_{ZX}-w_x/4 .
$$
Their difference has norm at most $O(v_0+e)+2u_x$ where $u_x$ is the retained incompatible entry mass at $x$ in row-density units. This follows by subtracting the two retained label vectors from the two ambient vectors. On good vertices $u_x\le 1$, $\int u_x\le e$, and both centered vectors have norm $O(\tau+v/\tau)$. On low vertices $u_x=0$. Consequently
$$
           \int \langle r_x,r'_x\rangle
                 \ge -O((v_0+e)^2)-O(\tau+v/\tau)e .
$$
For precise bookkeeping use the negative of half the squared difference. Bound the square of its ambient label term by $O((v_0+e)^2)$, and for the remaining term use the $L^1$ bound $2e$ times the uniform bound on the difference on good vertices plus $O(v_0+e)$. The cubic loss is at most $3v_0^{3/2}/4$, by $\int W_{XY} W_{YZ} W_{ZX}\le\prod\|W\|_F\le v_0^{3/2}$. Reducing $\tau$ again if needed, absorb the error proportional to $e$ in (5), whose constant stays positive as $\tau$ decreases. Hence
$$
                   T_{+,0}-D_0/4\ge c' e-O_\tau(v^{3/2}).        \tag{6}
$$

## 5. Restore the low vertices and their opposite pairs together

In the original actual measure, call a pair on good vertices external when its sampled owner is low. For $YZ$ its density $Q_1$ has every row and column integral at most $v/\tau$ by the caps on $XY,XZ$. Write $e_1$ for the sum over three axes of masses of external pairs whose sign differs from the canonical one. The sums here count original triples with exactly one low vertex, viewed from the opposite good pair.

On all-good queries with precisely one external pair, say $YZ$, the gain in $T_+-D/4$ is
$$
        \tfrac12\cdot\text{mismatch mass on that pair}
                           +O_\tau\big(v(v+e)\big).                \tag{7}
$$
Indeed replace the two incident retained kernels at the first vertex by unit densities and the canonical signs on full ambient measures. The cost is at most $O(v_0+e)$ times $v/\tau$ by the one-sided bounds on $Q_1$, using zero extension before replacement. The conditional positive probability at fixed $y,z$ is then $p_X(j+k)$ for a correct sign and $1-p_X(j+k)$ for an incorrect one. Apply (4). Two or more external pairs cost $O_\tau(v^2)$ in total.

At one low $x$ and good $y,z$, replace the opposite pair by full occupancy with its canonical sign. The integrated error is $O_\tau(v(v+e))$, since the low set has mass $O_\tau(v)$ and the opposite kernel costs $O(v_0+e)$ in $L^1$. On both incident edges restrict the actual samples to triples with the other two vertices good, at cost $O_\tau(v^2)$ by the original pair caps on two low vertices. For fixed $x$, both incident marginals now come from the same triple measure of mass $d'_x\le1$ in conditional units. Its opposite sign is incorrect on a submass $h_x$ counted in $e_1$. Retain only the correct submass in both independent samples for the positive numerator. By (3) its contribution is at least $(d'_x-h_x)^2/4$. Thus the centered loss is at most $d'_xh_x/2\le h_x/2$. Integrating and rotating costs at most $e_1/2$, exactly paid for by (7). Two low queried vertices cost $O_\tau(v^2)$. Combining with (6) proves (2).

## 6. A concentrated deletion attaining the order

Use the primary additive quotient $V=\mathbb F_2^2$. On each part a fraction $\alpha=\sqrt{2v}$ of the auxiliary letters is active, divided equally into two bits. At each compatible triple of classes $i,j,k$, delete two matched subsquares of side fraction $\alpha/2$ on the active letters. Their three equalities of bits, up to prescribed flips, are
$$
       a+b=h(i,j),\qquad b+c=h(j,k),\qquad c+a=h(k,i)
$$
over $\mathbb F_2$, with $(-1)^{h(i,j)}=H(i,j)$. These three relations are consistent exactly on compatible primary labels. At each compatible block they specify two disjoint triples of active bit classes. Elsewhere the block has full pair coverage.

For clarity, matched subsquares of the required sizes exist asymptotically at every sufficiently small fixed $\alpha$. Take an auxiliary alphabet of size $N$, with two designated groups of size $b$ where $2b/N\to\alpha$ and $N\ge4b$. First put two disjoint Latin squares of order $b$ on the corresponding diagonal blocks of the first $2b$ rows and columns. Put two Latin squares on the off-diagonal blocks using the **same** third alphabet of size $b$. This is a Latin rectangle on its occupied portion, and each of the $N$ symbols occurs at least $4b-N$ times there. A direct completion needs no extension theorem. To fill the remaining columns of the first $2b$ rows, the bipartite graph of missing row-symbol pairs has row degrees $N-2b$ and symbol degrees at most $2b\le N-2b$. Pad with dummy rows to a regular bipartite multigraph of degree $N-2b$ and use a decomposition into perfect matchings by Hall's theorem. Each matching fills one column on the real rows. To finish the rows, decompose the regular graph of missing column-symbol pairs in the same way. Relabel in each compatible block to give the prescribed two subsquares, then delete them. Every pair of primary labels occurs in just one compatible block. The resulting table has limiting density $1-v$, and every pair has the asserted missing indicator.

For independent queries the three one-edge missing probabilities are $v$, and each two-edge missing probability is $\alpha^3/4$, both unconditionally and at any primary triple. Conditional on compatible primary labels all three are missing with probability $\alpha^3/4$. On incompatible labels that probability is zero. Using the primary quadratic vertex signs gives the limiting positive proportion
$$
             \frac{1-3v+\alpha^3/2}{4(1-3v+11\alpha^3/16)}
               =\frac14-\frac{3}{16\sqrt2}v^{3/2}+O(v^{5/2}).
$$
For the subcubic version take a growing three stars colour as an additional independent coordinate. Multiplication of counts on all triangles preserves the limiting proportion and the ordered reciprocal counts are subcubic. This proves (1). We have not optimized the leading constant in (1).
