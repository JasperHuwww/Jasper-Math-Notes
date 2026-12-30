# Arbitrary fourth cells and random restrictions of the directional box norm

[PROOF, provisional hand proof] This is a separate direction from [all singleton data](all-singletons.md). In §§1–3 we work on **full** binary vector spaces. Section 4 transfers an upper estimate to genuine projective tables. Only the passage from small phase correlations to small box norm uses an external inverse theorem. No novelty or certification claim.

## 1. The additive test and its exact obstruction class

On a binary vector space $V$ put $v=u+x+y$ for independent uniform $u,x,y$. All tests are complex with absolute value at most one. Set
$$
 \mathcal A(f)=\sup_{g,h,w}|\mathbb E f(u,y)g(x,y)h(u,v)w(x,v)|,
 \qquad
 \rho(f)=\sup_{a,b,c,M}|\mathbb E f(u,y)a(u)b(y)c(u+y)(-1)^{M(u,y)}|,
$$
with $M$ an arbitrary binary bilinear form. Let $Q(f)=\|f\|_\square^8$ be the average of three multiplicative differences of $f$ with independent uniform increments $(g,0),(0,h),(k,k)$, where $\Delta_d f(z)=f(z+d)\overline{f(z)}$. Then
$$
                \rho(f)\le\mathcal A(f)\le Q(f)^{1/8}.            \tag{1}
$$
In fact
$$
 M(u,y)=M(x,y)+M(y,y)+M(v,u)+M(v,v)+M(v,x).
$$
The terms with first argument $v$ give $M(v,y)$, and $x+y+v=u$. Assign the first two terms to $g$, the next two to $h$, and the last to $w$. Put $a$ on $h$, $b$ on $g$ and $c$ on $w$ since $x+v=u+y$. This proves the first inequality. For the second, in the independent variables $(u,y,x)$ average successively along the subgroups
$$
       (g,0,0),\quad (0,h,h),\quad (k,k,0).
$$
They preserve respectively $(x,y),(u,v),(x,v)$. At each step drop the factor invariant on cosets by Cauchy, square the average on a coset and use a fresh uniform difference. Previous increments are held fixed. This leaves $Q(f)$ after three steps.

[EXTERNAL INPUT] Theorem 1.1 in [Ziegler, v2](https://arxiv.org/pdf/2612.23315v2#page=2), giving a proof of the inverse theorem attributed there to Astra, implies $Q(f)\to0$ if $\rho(f)\to0$, uniformly in dimension. Here $p=2$ makes $(k,-k)=(k,k)$. We use the theorem as a literature input, without auditing the entire proof chain. Thus the two suprema and the box norm vanish together. For real $f$, restricting the other three tests in $\mathcal A$ to real values changes its size by at most a factor of eight, by expansion.

## 2. Why unary data fail, even on one growing factor

We include a direct proof of the rank estimate in Ziegler Proposition 3.5 in the binary case. Write $\operatorname{alt} M=M+M^\top$ of rank $2r$. Then
$$
  \left|\mathbb E_{x,y} a(x)b(y)c(x+y)(-1)^{M(x,y)}\right|
                       \le 2^{-r/2}.                             \tag{2}
$$
The kernel $K(x,y)=c(x+y)(-1)^{M(x,y)}$, acting by probability average, has Hilbert–Schmidt norm at most one. Multiplying on the left by the diagonal sign $(-1)^{M(x,x)}$ makes the operator $\mathbb E_z c(z)T_z$ with $T_z f(x)=(-1)^{M(x,z)}f(x+z)$. It commutes with the unitaries $S_w f(x)=(-1)^{M(w,x)}f(x+w)$, as does its adjoint. The $S_w$ commute or anticommute according to $\operatorname{alt} M$. Choose $r$ hyperbolic pairs by symplectic elimination. In a top eigenspace of the squared singular operator diagonalize the commuting first members simultaneously, and take a common eigenvector. The $2^r$ products of distinct second members, in fixed order, send it to orthogonal vectors by the distinct signs of the first eigenvalues. Thus the largest squared singular value is at most $2^{-r}$ by the trace. This proves (2), even allowing unit $L^2$ tests $a,b$.

Take $V=\mathbb F_2^{2r}$ and $M(x,y)=\sum_{j=1}^r x_j y_{r+j}$. Then $f=(-1)^M$ gives $\mathcal A(f)=1$ but every unary product without the bilinear factor has correlation at most $2^{-r/2}$. The same separation holds up to $o(1)$ on a single projective table of order $2^{2r}-1$ with the actual symbol $B$. Couple uniform inputs on $V$ to nonzero letters. Outside zero inputs and the two events $u=y$ or $x=u+y$, both square laws use $v=u+x+y$. For the unary tests only $u=y$ and zero inputs need be discarded. Extend bounded tests by zero where necessary. The error in either comparison is $O(2^{-2r})$. In particular the fourth cell cannot be upgraded from arbitrary singleton data to arbitrary data even by allowing **all** unary symbol tests in the correlation criterion.

## 3. A dimension-free random slice lemma

Let $V=\prod_i V_i$. Freeze both input words on the same random set $S$, using independent uniform letters $z$ there, and denote the section on the remaining product by $f_z$. For independent inclusion with probabilities $p_i$ and $p_*=\max_i p_i$,
$$
        0\le \mathbb E_{S,z}Q(f_z)-Q(f)\le 3p_*^{1/3}.             \tag{3}
$$
The same proof gives $d p_*^{1/d}$ for $d$ directions with independent uniform product increments mapped coordinatewise by homomorphisms. No bound on $\sum_i p_i$ is needed.

Indeed, average the basepoint over the entire space and force the increments to vanish on the indicated sites. Holding the other increments fixed, the average in one direction has the form $\|\mathbb E(H\mid\text{cosets of the allowed translations})\|_2^2$, with $H$ a product of differences using the other increments, bounded by one. It can only increase when that direction is further restricted. Take three **independent** sets $S_1,S_2,S_3$ with site probabilities $p_i^{1/3}$ and put $S=S_1\cap S_2\cap S_3$. Restrict direction $j$ on $S_j$ in place of $S$. This increases the average. After averaging each set independently, the increment transition in that direction is the tensor product of
$$
                 p_i^{1/3} I+(1-p_i^{1/3})P_i ,
$$
where $P_i$ averages over that direction at site $i$. It differs from $\bigotimes_i P_i$ in operator norm by at most $p_*^{1/3}$, by the simultaneous orthogonal decomposition into constant and centered parts along those subgroup cosets. Replace one direction at a time to obtain (3). The lower bound is the original monotonicity.

For a uniform $s$-subset of $m$ sites one obtains $o(1)$ error whenever $s=o(m)$. Couple by a uniform random ordering to an independent subset of rate $\sqrt{(s+1)/m}$ which contains it with probability $1-o(1)$, and use monotonicity. Also, if independent copies of $S$ intersect with probability $o(1)$, first sample $m$ copies. With probability $1-o(1)$ for fixed $m$ they are disjoint. Treat the disjoint sets as $m$ blocks and leave all positions outside them always free. The same proof applies with zero rate on the exterior. Choosing a uniform one of the $m$ blocks then letting $m$ grow gives $o(1)$ error. Freezing the exterior unconditionally could increase the reference norm and is unnecessary.


## 4. A sufficient criterion at bounded total reciprocal cost

Use genuine projective tables $P_i=V_i\setminus\{0\}$, $b_i=|P_i|$ with $b_*=\min_i b_i\to\infty$ and $\sum_i 1/b_i\le C$. Consider any one of the four fields $f$ under the original uniform matched law and let $(I,t)$ record its own diagonal mask and letters. Write $F_{I,t}$ for its restriction to those data, extended by zero to all pairs of full words off $I$ unless each site there consists of two distinct nonzero letters. Then
$$
 |\mathbb E f g h w|\le e^{O(C)}
                 \left(\mathbb E_{I,t} Q(F_{I,t})+o(1)\right)^{1/8}.   \tag{4}
$$
In particular $\mathbb E_{I,t}\rho(F_{I,t})=o(1)$ suffices for cancellation against all three other fields, by the external input in §1. We do not assert necessity.

Use the types in [one diagonal §1](one-diagonal.md). Reveal which of $T,A,D,C$ occurs and all its local letters, leaving $O,J$ together. Conditional on $I,t$, the extra revealed sites $S$ outside $I$ occur independently with probability $2/b_i$ at each site. Indeed each cell is diagonal in type $T$ and one other type, and at its off-diagonal positions there are two remaining exceptional types of mass $(b_i-1)/b_i^2$ each before conditioning. The ordered pair seen by $f$ on each extra site is uniform distinct nonzero by linear symmetry, even given the type.

On the remaining sites the joint law is exactly an additive square conditioned on all four cells consisting of distinct nonzero pairs. To see this, an additive square satisfying the restriction has both middle symbols equal under the Steiner rule, and every allowed outcome has the same probability. Conversely $O,J$ give precisely these outcomes. The conditioning probability on each site is at least $1-6/(b_i+1)$ by the four nonzero and two nonzero-sum requirements. Its product is at least $e^{-O(C)}$. Place all four restrictions inside the four fields by zero extension, and apply (1) to the slice of $F_{I,t}$ on $S$. Any position can be used, by the row and column swaps of the **additive** law. No such symmetry of the original projective law is required.

The distribution of the extra frozen pairs in this upper bound differs from uniform full pairs in total variation by at most $\sum_{i\notin I}(2/b_i)3/(b_i+1)=o(1)$. Now use Jensen and (3). This proves (4). The denominator comparison, unlike (3), cannot be used at unbounded total cost.

## 5. The conditioning useful for the finite test

Let $a=2^d-1$, $L\to\infty$, $L/a\to0$. Use the uniform tested rectangles of the one-diagonal layer with three distinct positions $i,j,k$ of types $A,D,C$. For a mark on that layer write $F_{i,t}$ for its section at diagonal position $i$ and letter $t$, extended by zero as above. Write $d_{i,t}$ for its density under the **allowed** off-diagonal marginal, $\bar d_i=\mathbb E_t d_{i,t}$ and $\delta=\mathbb E_i\bar d_i$. For any $|f|\le1$ in a single slot of the test the bound improves to
$$
        |\mathbb E_{\rm test} f g h w|
             \le (\mathbb E_{i,t}Q(F_{i,t})+o(1))^{1/8}+o(1).      \tag{5}
$$
Here $i,t$ index that slot's own diagonal, uniformly distributed. The proof of (4) applies with the uniform two-subset case of (3), since the extra two positions are uniform outside the given one. The cost of conditioning on $O,J$ is now $1+o(1)$.

It follows for a common Boolean mark that if $\mathbb E_{i,t} Q(F_{i,t}-d_{i,t})=o(1)$, its four-hit probability equals
$$
              \delta^2\,\mathbb E_i\bar d_i^2+o(1)
                          \ \ge\ \delta^4-o(1).                   \tag{6}
$$
Indeed, the residual actually extended by zero differs from the displayed centered function on a set of full-pair measure $O(L/a)$, which costs $o(1)$ by telescoping the eight factors with uniform base marginals. Replace one field at a time by its section mean using (5). The two outer diagonal letters form a uniform distinct pair on a common index, independent of the two remaining letters at their separate indices. Sampling letters and indices instead with replacement costs $O(1/a+1/L)$. This gives (6).

Consequently every putative positive-density sequence with no tested rectangles in this regime has a positive proportion of sections correlating by a fixed positive amount with a box phase **after centering**. This last phase description uses the cited inverse theorem. One may use the regime $L/a\to0$ when searching for a small finite independence ratio by [one diagonal (1)](one-diagonal.md). Equation (6) does not give the needed conclusion for arbitrary marks.

