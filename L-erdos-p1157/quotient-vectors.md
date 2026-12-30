# Conditional adjacent products in a quotient

[PROOF, provisional hand proof] A group argument at **one prescribed pivot**. The first step also applies to arbitrary complete Latin lifts. The conclusion transfers a fixed-density input about a quotient to a strict half gap in the original group. Only the lowest nonlinear representations need to be accounted for. There is no degree cutoff on the kernel of the quotient map.

## 1. Four conditional inner products

Let $L$ be a full Latin table with row, column and letter sets of size $n$. Suppose there are maps of each part onto the corresponding part of a full Latin table $B$ of order $m$, commuting with the entries, with every fibre of size $l=n/m$. Above each cell the induced table is full Latin on the fibres by injectivity and size.

Give $L$ a sign $f$ on every cell. An ordered square consists of two independent uniform cells with a common uniform letter and the two crosses, including repetitions. More precisely, given the letter, choose the rows independently uniformly. Let $p$ be its probability of being monochromatic. For a base cell $(i,j)$, use the vectors
$$
     v_{ij}(x)=\mathbb E_{y\mapsto j}f(x,y)\quad(x\mapsto i),
 \qquad
     w_{ij}(y)=\mathbb E_{x\mapsto i}f(x,y)\quad(y\mapsto j).
$$
Take the real probability inner products on the indicated fibres. Both vectors have norm at most one. For a base square on rows $i,k$ and columns $j,l'$ put
$$
 \begin{split}
 \mathcal L={}&\langle v_{ij},v_{il'}\rangle+\langle v_{kj},v_{kl'}\rangle\\
 &+\langle w_{ij},w_{kj}\rangle+\langle w_{il'},w_{kl'}\rangle .
 \end{split}
$$
Then, averaging over ordered base squares,
$$
                            \mathbb E|\mathcal L|\le 8p .          \tag{1}
$$

Indeed condition on the complete base sample, namely its two ordered rows and common letter. The two lifted rows and the lifted letter are independent uniform on their fibres. In either lifted row the two columns are conditionally independent uniform on their respective fibres given that row. The same holds for columns by symmetry, also when the base square repeats. Thus $\mathcal L$ is the conditional expectation of the sum of the four adjacent sign products. This sum is the product of the sums on the two opposite pairs. It is $4$ on monochromatic squares, $-4$ on alternating squares, and zero otherwise. Its unconditional mean is nonnegative, since each adjacent product averages to a mean square. This proves (1).

## 2. A compactness argument for vectors with changing dimensions

Suppose along a sequence that $p=o(1)$ and that $B$ has the uniform square bound
$$
 \forall\alpha>0\quad
 \inf_{B,\,|S|\ge\alpha m^2}\Pr[\text{all four base cells in }S]>0,        \tag{2}
$$
with repetitions. Then
$$
       \mathbb E_{ij}\left|\mathbb E_{x\mapsto i,\,y\mapsto j}
                                          f(x,y)\right|^2=o(1).   \tag{3}
$$
In fact every fixed number of principal components of both vector families has vanishing mean square.

Work with $v$ first. At each $i$ choose coordinates in an orthonormal eigenbasis of the covariance $\mathbb E_j v_{ij}\otimes v_{ij}$ without mean subtraction, with decreasing eigenvalues, padding by zeros. Use the same coordinates for all $j$ at this $i$. Make the corresponding choices at each column for $w$. All coordinate vectors thus belong to the weakly compact unit ball of $\ell^2$, metrized by coordinatewise convergence. For independent uniform $j,l'$ at any fixed $i$, the expected square of the inner product on coordinates beyond $K$ equals the sum of squares of the tail eigenvalues. This is at most $1/(K+1)$ by the trace bound. This estimate passes to each adjacent pair of the base square. Indeed its row and the two columns are independent uniform by Latin uniqueness. The column version holds as well.

Suppose along a subsequence one of the first $K_0$ coordinates has a nonvanishing second moment for a uniform cell. Pass to a joint weak limit of the two vectors at each of the four slots on the same square, a finite product of these compact metric spaces. Every slot has the same marginal law $\mu$. In the limit
$$
                              \mathcal L=0\quad\text{a.s.}         \tag{4}
$$
To justify the inner products, truncate at fixed $K$ and pass to the limit for the continuous finite sums. The expectation of their absolute total is at most $4/\sqrt{K+1}$ by (1) and the tail estimates. Now increase $K$ and use bounded convergence in the limiting experiment.

Every Borel cell set $U$ in the two-vector space with $\mu(U)>0$ has positive probability of containing **all four limiting slots**. First check this for a compact subset $C$ of positive mass. Every closed $1/j$-neighbourhood of $C$ contains an open neighbourhood of mass at least $\mu(C)$. Along the finite sequence its fraction has liminf at least $\mu(C)$. By (2) all four slots fall in the closed neighbourhood with probability bounded below independently of $j$, using the density floor $\mu(C)/2$. The closed-set inequality passes this bound to the limit. Intersect the neighbourhoods and use continuity from above. Inner regularity gives the assertion for $U$.

By the assumed second moment, $\mu$ gives positive mass to pairs whose combined norm is bounded away from zero. The norm topology is separable and its balls are weakly Borel. Take a small norm ball of positive mass about a pair $(v_0,w_0)\ne(0,0)$ such that the four inner products sum to a strictly positive number for any four slots there. At the centre the sum is $2\|v_0\|^2+2\|w_0\|^2$. The preceding paragraph contradicts (4).

Finally, the mean square in (3) is bounded by the average over rows of the top covariance eigenvalue, by testing against the constant unit vector. That eigenvalue is exactly the second moment in the first principal coordinate. This proves (3). The passage to norm balls took place only after taking the weak limit and proving (4). In particular no relation between a covering number and the modulus in (2) is needed.

## 3. A finite version with no weak limit

Suppose (2) has a common lower bound $c(\alpha)>0$ at density $\alpha$. Fix $0<\sigma\le1$ and assume that the average sum of the **first** covariance eigenvalues for $v$ and $w$ is at least $\sigma$. The following gives $p\gg_{\sigma,c}1$.

Use heads of length $K\ge1$ in each family. A set of cells of density at least $\sigma/4$ has combined squared head norm at least $\sigma/2$, since this variable is at most two. Divide the two heads on this set into at most $M(K,\sigma)$ bins of combined Euclidean diameter $\sqrt{\sigma/8}$. Such a finite bound follows by a grid in $[-1,1]^{2K}$. At least
$$
                      b_K=c(\sigma/(8M(K,\sigma)))
$$
of base squares have all four readings in one such bin, even if a fraction $\sigma/8$ of all cells was discarded first. For each of these squares the four head inner products sum to at least $3\sigma/4$. Indeed the sum of the four combined squared norms contributes at least $\sigma$ after division by two, and the four squared edge differences cost at most $\sigma/4$ after that division.

Take $K'>K$ so large that $4/\sqrt{K'+1}<\sigma b_K/8$. The four products beyond $K'$ therefore cost at most $\sigma b_K/8$ in full mean absolute value. If the combined mean squared mass on the intermediate coordinates is at most $\sigma^2/32$, discard **cells** on which the combined intermediate squared norm exceeds $\sigma/4$, before binning. The lost fraction is then at most $\sigma/8$. On each surviving square the four intermediate inner products cost at most $\sigma/2$ by Cauchy, counting each vector once in the edge sum of half squared norms. We get $8p\ge \sigma b_K/8$ by (1).

Start at $K=1$ and iterate $K\mapsto K'$ for more than $64/\sigma^2$ steps. The total combined mean squared mass is at most two, so one of these steps meets this budget. Taking the minimum of the finitely many lower bounds proves the claim.

## 4. A quotient criterion with a fixed cutoff

Let $G$ have a quotient $Q$ through which **every irreducible complex representation of dimension two through seven** factors. Linear characters need not factor through $Q$. On any such family where $Q$ satisfies (2), there is a uniform cubic two-colour count at a single specified group pivot, and a strict half gap with cubic supersaturation on marks at this pivot. The constants may depend on the bound for $Q$ in (2). For example $Q$ may be a direct product of arbitrarily many bounded-order groups and an arbitrary abelian group by [product steps §§2–3](ramsey/product-steps.md). There is no assumption of a splitting or of a representation-degree bound internal to the kernel.

Here are the details including the improved cutoff. In the convention $L(x,y)=xy^{-1}$ suppose $p=o(1)$. Write $e$ for the even parity probability. By [odd group words (4)](odd-group-words.md),
$$
                 2e\le-\langle f,M f\rangle+o(1),\qquad
          M f(x,y)=\mathbb E_t f(xt,yt^{-1}).
$$
The negative spectral summands at degrees two through seven are functions on $Q^2$. By (3) they have total squared mass $o(1)$. All other summands have eigenvalue at least $-1/8$, so $e\le1/16+o(1)$. Even without further inputs the same argument with degree cutoff fifteen and [odd group words (1)](odd-group-words.md) suffices for that weaker cutoff.

For seven use the second spectral estimate from [group crossing §§2–4](ramsey/group-crossing.md). We give its short derivation for this application. For each label $s$ form the symmetric sign kernel
$$
 A_s(a,b)=f(sa,a)f(sb,b)f(sa,b)f(sb,a).
$$
The directions $i,j$ are uniform independent of $x,y$. Put $R(x,y;i,j)=f(x,y)f(xi,y)f(x,yj)f(xi,yj)$ and let $U$ interchange $i,j$. By [odd group words (3)](odd-group-words.md),
$$
  \mathbb E_s\operatorname{tr} A_s^4=\langle R,MUR\rangle,\qquad
  \mathbb E_s\operatorname{tr} A_s^3=\langle R,UR\rangle .
$$
Indeed the four indices $v,vi,vt,vtj$ are independent uniform with $v=yt^{-1}$, independently of $s=xv^{-1}$, and the second identity sets $t=1$. The traces use probability normalization. The first is at least $(1-2e)^4$ by Cauchy twice on the constant vector and Jensen. On the other hand $M$ acting only on the starts commutes with $U$ and has spectrum in $[-1/2,1]$. Thus
$$
              (1-2e)^4\le 1/2+\tfrac12\Pr[R=UR].
$$
The positive edges of $A_s$ within either common diagonal colour have negligible mean density, by the alternating and monochromatic bound in §1. Hence the positive triangle density is $o(1)$. In the second identity the product of three signs is positive for an odd number of positive edges. Inclusion-exclusion and Jensen on positive degrees give
$$
     \Pr[R=UR]\le 3e-6e^2+o(1).
$$
At $e=1/16$ the lower bound is $2401/4096$ and the upper bound is $2384/4096$. Smaller $e$ increase the discrepancy. This contradiction proves the palette claim. Apply [local flips §5](local-flips.md) for the density claim.

The two uses of $M$ have different inputs. The $-1/8$ bound applies only in the first test with $f$. In the second test with the four-variable $R$, the full $-1/2$ bound is needed. There is no assumed conclusion about the conditional means of $R$ on $Q$.

## 5. A necessary failure of density recurrence

For each finite $G$ let $Q_7$ be the image of its simultaneous representation in the product of the irreducible unitary groups with dimensions two through seven. An empty product gives the trivial quotient. In particular any failure of the one-pivot half gap on arbitrary groups would supply a sequence of these $Q_7$ with a fixed positive-density subset of their own tables having vanishing normalized count of matched squares. The density supplied is not necessarily near half. Nor is (2) proved here for arbitrary subgroups of products of the indicated unitary groups.

## 6. Finite checks

[DATA] [Integer checks](code/check_codex_local_flips.py) verified (1) on 180 signings of lifts with independently permuted local tables. The conditional identities included 13,230 squares, 2,730 with repeated base row. The same script tested 720 label moments and 240 spectral comparisons in §4. The compactness and group deductions are hand proofs.
