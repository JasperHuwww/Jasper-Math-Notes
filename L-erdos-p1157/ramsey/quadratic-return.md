# Quadratic return on the one-diagonal layer

[CANDIDATE PROOF modulo LIT, highest priority for independent audit] This attempts to close the positive-density problem for products of binary projective Steiner tables. It depends on the middle projection of [zeroed middles](zeroed-middles.md) through [common unaries](common-unaries.md) and [common bilinear](common-bilinear.md), using the three-direction inverse theorem cited in [box slices §1](box-slices.md). It does not need the two-update criterion, the high-rank hidden-site estimate or any overlap or singleton inverse results. No external certification or novelty claim. The proof below focuses solely on the one-diagonal test with $L/a\to0$, avoiding all positive-cost extensions.

## 1. Target and model

We seek to prove that the uniform one-diagonal test of [one diagonal §1](one-diagonal.md) has positive four-hit probability bounded away from zero at each fixed positive density whenever
$$
                  L\to\infty,\quad a=2^d-1\to\infty,\quad L/a\to0.
$$
This suffices for arbitrary lengths, orders and densities via the finite-test transfer in that note, subject to its own inputs.

Suppose otherwise and take a limiting sequence with density bounded below and four-hit probability tending to zero. Use the limiting conventions in common unaries §3. Only countable lists of ordinary random labels will be needed after the projection. Write $V=(\mathbb F_2^d)^L$. A private label in the finite model consists of a uniform position and a uniform full-space letter at that position, also denoted by a lower-case letter such as $j$ for the word equal to that letter there and zero elsewhere. The index is retained even when the letter is zero. Its coordinate set is denoted by the corresponding capital letter $J$. A cell with private data $J,j$ has row $u$, column $y$ agreeing with $j$ at $J$ and independent uniform elsewhere, and symbol $s=u+y+j$.

We may work in the full model of common unaries (2). The three distinct uniform positions $I,J,K$ correspond to the common outer diagonal, the first middle diagonal, and the second middle diagonal. At these sites use the following independent uniform pairs $t,r$; on the complement use the additive square.
$$
\begin{array}{c|rrrr|r}
    &x&y&u&v&s\\ \hline
 I&t&t&r&r&t+r\\
 J&r&t&t&r+t&t\\
 K&t&r&r+t&t&t
\end{array}                                                       \tag{1}
$$
In this table $s$ is the common middle symbol. In the actual test all ordinary sites require the four nonzero unequal cell restrictions. For each fixed set of indices the cost in total variation of all replacements is $O(L/a)=o(1)$. Use any bounded extension of the mark, say zero whenever any cell restriction fails. Single-slot reference laws are exactly the cell model just described.

Write $F$ for the mark and $G$ for its orthogonal projection in the limit to the closed span of
$$
          A(u)B(y)C(s)e(J,j)(-1)^{M(u+j,y+j)},                    \tag{2}
$$
where $M$ ranges over sequences of binary bilinear forms and the other factors are arbitrary bounded sequences. This span is the closed span of a unital conjugation-closed algebra, and $G$ has a $[0,1]$-valued representative. As in zeroed middles §5, projecting both middles and retaining the two actual outer marks gives
$$
               \mathbb E F(A)F(D) G(B') G(C')=0                   \tag{3}
$$
in the limit, with $A=(x,y)$, $D=(u,v)$, $B'=(u,y)$, $C'=(x,v)$. We prove a contradiction to (3). Lowercase variables such as $j,k$ inside a bilinear or quadratic form always mean the zero-padded words.

## 2. A countable phase basis and labels

Take a countable collection of products (2) sufficient to generate $G$ by $L^2$ approximation. Choose a basis $M_1,M_2,\ldots$ of the span of their bilinear forms modulo forms of bounded alternating rank along the ultrafilter. This is a finite or countable binary vector space basis. The bounded-rank forms are a subspace by subadditivity. Every nonempty finite sum of basis forms has alternating rank tending to infinity. A bounded-rank remainder sign on zeroed inputs splits into a bounded sum of unary products and private scalars as in zeroed middles §4, using the modulo-four refinement of the symmetric part. Include the requisite unary and private functions in the countable lists.

Let $E$ be the product of one copy of $\mathbb F_2$ per basis element, with Haar probability $\lambda$. Empty and finite lists are allowed. Use vector notation
$$
     M(r,c)=(M_l(r,c))_l,\quad Q(r)=M(r,r),\quad
     P(r,c)=M(r,c)+M(c,r),\quad
     D_h(p)=Q(h)+P(h,p).
$$
Thus $Q(p+h)=Q(p)+D_h(p)$. Every nontrivial continuous character on $E$ is indexed by a nonzero finite binary combination $b$. We use $b\cdot M$ and similarly for the other vectors.

Write $R,C,S,Y$ for the row, column, symbol and private labels, defined by countable lists of bounded real functions on the corresponding variables. Complex factors can be recorded by two real coordinates. Enlarge the labels as follows.

* Include $Q(s)$ in the symbol list. Take the countable frequency list used for the symbol kernel in [unary return §2](unary-return.md), including the largest $m$ Fourier coefficients of each test from a countable dense family of continuous cylinder functions of the enlarged symbol list, for every fixed $m$.
* For every finite $b$, include also the $m$ most probable full linear forms
$$
             \ell_b(h)=b\cdot P(h,\cdot)
$$
under a fresh private draw $h$, for all fixed $m$. Break ties arbitrarily at each index. Include in $Y$ the events of equality to each listed linear form for each $b$, and $Q(h)$.
* Denote by $\pi$ the vector of all listed character bits, using additive notation. Include $\pi(r),\pi(c),\pi(s),\pi(h)$ in the respective labels. We can close the frequency list under finite sums. The frequency values may obey relations. We use only their actual limiting distribution.

All spaces are standard Borel, realized as countable products of compact metric spaces with their limiting laws. Labels and functions of labels refer to their limiting random variables unless a finite calculation is indicated. Testing continuous cylinder functions suffices for all joint distributions. One can equivalently take a subsequence realizing the countably many moments. The cell projection has a measurable representation
$$
               G=g(R,C,S,Y,\beta),\qquad \beta=M(u+j,y+j),       \tag{4}
$$
with $0\le g\le1$. In particular $G$ is the conditional expectation of $F$ on these labels. Indeed they generate $G$ and all their bounded cylinder products belong to the closed span of (2). All private information added in this section depends on the individual private draw, not on the ambient realization of $p$.

## 3. Laws of the symbol and the two phases

The following properties hold in the limit.

**Single cell.** The labels $R,C,Y$ are independent. The word symbol has frequency label
$$
                   \pi(s)=\pi(r)+\pi(c)+\pi(h).
$$
Given $R,C,Y$, the symbol label has its single-word law conditional on this frequency label, and the cell phase $\beta$ is an independent Haar draw on $E$.

**Matched cells.** Put $p=x+y$ and $z=p+j=u+v+k$. Let $i$ and $i'$ be the private defect words on $I$ in the two outer cells. Record on the first side
$$
 W_1=(R(x),C(y),F(A),Y(J,j),B_1),\qquad
 B_1=M(x,y)+Q(x)+Q(y)+Q(j)+M(z,j),
$$
and on the second side
$$
 W_2=(R(u),C(v),F(D),Y(K,k),B_2),\qquad
 B_2=M(u,v)+Q(u)+Q(v)+Q(k)+M(z,k).
$$
Record $\pi(z),Q(z)$ as common labels. Conditional on these labels and both sides, the middle symbol label has its single-word law given
$$
        \pi(s)=\pi(x)+\pi(u)+\pi(z)
               =\pi(u)+\pi(y)+\pi(j)=\pi(x)+\pi(v)+\pi(k).
$$
The first middle phase is an independent Haar draw, and the other is specified by
$$
                     \beta_1+\beta_2=B_1+B_2+Q(z)+Q(s).          \tag{5}
$$
Indeed, in [zeroed middles (2)](zeroed-middles.md) substitute $p=z+j$. Then $Q(p)+M(j,p)+M(p,k)+M(j,k)+Q(j)+Q(k)$ equals $Q(z)+Q(j)+Q(k)+M(z,j)+M(z,k)$.

Here are proofs of the distributional assertions. In a single cell, independence of $R,C,Y$ follows by averaging the conditional means at the random frozen site. Each bounded test of a word has mean squared projection onto its uniformly chosen site at most $1/L$ after centering. The symbol kernel assertions follow from unary return §2, here with no punctured-space normalization. For the matched version one may include the new side bits and common labels in the tests. At fixed special letters and $p$ on the ordinary sites, $z$ is fixed, each $B_i$ depends just on the corresponding outer row and $p$ with the fixed data, and the two tests still separate in $x,u$. The Fourier maximum of the symbol residual after freezing the three sites controls the integral, as there. The added frequency coordinates of $S$ are already determined by the conditioning data. No independence of selections from the frozen symbol is assumed in the error estimate.

For the phase assertion in one cell, any nontrivial finite combination has diverging alternating rank on the complement of the private site in probability. For each fixed rank a fixed witnessing minor avoids the random deletion with probability $1-o(1)$. At fixed private data apply the unitary bound of [box slices (2)](box-slices.md) against the three word tests. For the matched assertion fix special letters and $p$ again. On the ordinary space $y=x+p$ and the phase of $B'$ has bilinear part $M(u,x)$ in $u,x$ up to linear terms. All other tests, including any symbol test at $s=x+u+p$, separate into a function of $x$, a function of $u$ and a function of $x+u$. The same rank bound applies. This proves conditional Haar uniformity by testing every nontrivial finite character. Equation (5) determines the joint phase law.

Finally, under the single-word law, $Q(s)$ is Haar on $E$ independently of $\pi(s)$. Every nontrivial finite quadratic combination has vanishing correlation with every linear character. Squaring the bias and averaging in one difference bounds the square by the fraction in the radical of the polarization. Write the single-word symbol sampler as
$$
                 \mathcal S(\ell,q,U),                           \tag{6}
$$
with frequency $\ell$, quadratic value $q$ and an independent uniform seed $U$. This uses the conditional law of the *entire* $S$ given its two indicated components. It can be specified arbitrarily on null conditioning sets.


## 4. A mixture of two independent sides

For the common labels and $W_1,W_2$ in §3 we have a representation as independent identically distributed sides given a random parameter $Z$ containing $\pi(z),Q(z)$. The row marginal on either side is independent of $Z$. Here are the exact side rules before passage to the limit, following unary return §3.

Draw $I$ uniformly and $z$ zero at $I$ and uniform elsewhere. Given $I,z$, draw each side independently. In the first draw choose a fresh private $J,j$ outside $I$, put $p=z+j$, choose uniform $x$ on the whole space and put $y=x+p$. The outer cell has private letter $x_I$. Use the definitions of $W_1,B_1$ in §3. Use the same rule with $K,k,u,v$ for the second side. This preserves the joint limiting law of the specified labels.

Indeed drawing $J,K$ with replacement costs $1/(L-1)$. For distinct indices the actual $z$ in (1) is uniform outside $I$ independently of $j,k$. The actual rows are independent ordinary uniform words except that at $J,K$ they have forced values given by $p,j,k$ and at $I$ the letters are two fresh independent ones. For a finite character of $B_1$ the part depending on the outer row is a function just of $x,p$, since $y=x+p$. The terms $Q(j)+M(z,j)$ are scalars at fixed data. The same holds for the second row. Test the side laws by products of such characters and cylinder functions in the other individual labels. At fixed $I,p$ the marginal values of the forced $x$ at $J,K$ are uniform independent, since from (1) they are $p_J+j_J$ and $k_K$. The positions $J,K$ are uniform distinct outside $I$ independently of $p$. Thus the mean absolute error in replacing the conditioned row test by the ordinary row mean is at most its bound times $\sqrt{2/(L-1)}$ by tensor supports. Drop all bounded scalar factors in estimating this error. For the other side use $p'=z+k$ and the analogous marginal. In particular no row test depending jointly on $J,j$ and $x$ was placed inside the support estimate. This proves the claimed law comparison. Take the random conditional measure of one side together with $\pi(z),Q(z)$ to a limiting joint law, as in unary return §3. In the independent experiment the unconditional row given $I,z$ is exactly uniform.

It will be useful to view one side equivalently as follows. Draw the outer cell as in §1, with its own private $I,i$, so $p=x+y$ is zero there and uniform elsewhere. Take $J,j$ independently (a collision is negligible), and set $z=p+j$. These two descriptions agree by uniform translation on the complement of $I$. In particular $R_1,C_1,Y_1$ are mutually independent, where $Y_1$ denotes the **fresh middle** label on that side. Also
$$
          \pi(z)=\pi(x)+\pi(y)+\pi(j),\qquad
          Q(z)\text{ is Haar independently of }(R_1,C_1,Y_1).    \tag{7}
$$
For the second assertion fix the indices and private letters and test a nontrivial character of $Q(x+y+j)$. The cross term on the free $x,y$ is the alternating matrix of that combination restricted off $I$. It has diverging ordinary rank in probability. Its sign has operator norm $2^{-\operatorname{rank}/2}$, by summing a linear character over one input in the squared operator. This suffices against separated row and column tests. The same proof gives
$$
       Q(p)\text{ is Haar independently of }
                     (R_1,C_1,Y(I,i),D_i(p)).                    \tag{8}
$$
Indeed at fixed $i$ any finite character of $D_i(p)$ is linear in $p$ up to a scalar. Neither assertion includes independence from $F(A)$.

## 5. Two changes of measure

Use the representation from §4 and write the sides as $(R_l,C_l,F_l,Y_l,B_l)$ for $l=1,2$. Take $q,T$ independent Haar on $E$ and $U$ uniform on $[0,1]$, independent of the sides and base. In (3) the two values of (4) can be sampled as follows, with the **same** symbol and the two indicated phases:
$$
\begin{array}{c|c|c|c|c|c}
  &\text{row}&\text{column}&\text{symbol}&\text{private}&\text{phase}\\ \hline
 1 & R_2&C_1&\mathcal S(\pi(u)+\pi(y)+\pi(j),q,U)&Y_1&T+B_1\\
 2 & R_1&C_2&\mathcal S(\pi(x)+\pi(v)+\pi(k),q,U)&Y_2&T+B_2+Q(z)+q
\end{array}                                                       \tag{9}
$$
This is (5), using Haar translation invariance. The two displayed frequency arguments coincide.

First use the row change of measure of unary return §4. For increasing generating finite partitions $\mathcal P_m$ of the row label with marginal $\mu$, tilt by
$$
        D_m=\sum_{\mu(B)>0,\ B\in\mathcal P_m}
              \frac{1_{R_1,R_2\in B}}{\mu(B)} .
$$
Each density is bounded. The two sides remain independent identical draws given $Z$ and the selected bin, with the same single-side marginals as before. By (3) the expectation of the product with the two outer marks remains zero.

In (9) replace the row on each side by its **own** row, also in the frequency argument. The two frequency arguments then both become $\pi(z)$. This costs $o_m(1)$ in expectation. Indeed for side one the input $T+B_1$ is Haar independently of all side data, $q,U$. For side two use $T+B_2+Q(z)$ as this independent input, adding $q$ inside the function. In each individual error estimate, the other factor can be dropped. Conditional on the bin the two row labels are independent with the respective within-bin law even if one also specifies the corresponding $C_l,Y_l$ of the side being tested. This follows from the constant conditional row marginal given $Z$ for the opposite side and the product marginal of $(R_l,C_l,Y_l)$ for the tested side. The two evaluations of the measurable function in that error therefore differ in mean square by twice its conditional variance after revealing the bin, column, private label and independent seeds. This tends to zero as in unary return (6). In particular no independence of $B_l$ from its own row has been asserted.

Now, for fixed $h$, tilt the resulting expectation further by
$$
             2^{h'}1_{\{q_{\le h}=Q(z)_{\le h}\}},               \tag{10}
$$
where $h'$ is the number of coordinates available up to $h$. The new expectation still tends to zero as $m\to\infty$ at fixed $h$, by nonnegativity and the bound $2^{h'}$. The second tilt preserves all side and base marginals. In the new expression replace $q$ by $Q(z)$ throughout, including in the second phase. The cost is $o_h(1)$ uniformly in $m$. In fact by (7), in either single-side marginal conditional on $R_l,C_l,Y_l$, the two values $q,Q(z)$ are independent Haar completions of the same uniform prefix. The phase input $T+B_l$ is independently Haar. For the symbol change, in the second factor one can first regard $T+B_2+Q(z)+q$ as independently Haar. The conditional variance argument on the finite prefixes gives the desired bound for the replacement inside $\mathcal S$. For the remaining phase change the shift $Q(z)+q$ is zero on the first $h$ coordinates. Approximate the bounded function by conditional expectation on the first $h$ phase bits and all its other arguments. Both phase inputs have the same uniform marginal independently of those arguments, giving $o_h(1)$ in $L^1$. These estimates use only single-side marginals, and the same independent seed is retained.

After these changes the two factors, including their outer marks, are evaluations of the **same** function on the two sides with shared $Z$, bin, $U,T$. Their expected product is at least the square of the single-side mean by Jensen. The latter mean does not depend on $m,h$. Taking the limits in order proves that (3) implies
$$
     \mathbb E F(A)\,
       g(R(x),C(y),\mathcal S(\pi(z),Q(z),U),Y(J,j),T)=0 .         \tag{11}
$$
Here we absorbed $B_1$ in the independent Haar phase after returning to a single side. The remaining task is to show that switching the private letter and the quadratic input in (11) preserves positive mass. Pointwise continuity of the label functions is not available.


## 6. Fresh and original derivative labels

For one side use the last description of §4, with outer private $I,i$, fresh private $J,j$, $p=x+y$ zero on $I$, and $z=p+j$. Denote the common private label law by $\nu$. For a label $y_0$ and each finite $b$, say $b$ is recorded at $y_0$ if the private linear form $\ell_b$ in §2 equals a member of the countable frequency list. This equality is a measurable event recorded by the label. Take the first such member when there are duplicates. For a fixed frequency value vector $l=\pi(p)$ set
$$
 \mathcal K(y_0,l)=\{d\in E:\ b\cdot d=b\cdot Q(h)+\ell_b(h)(p)
                            \text{ for every recorded } b\}.      \tag{12}
$$
In this formula $Q(h)$ is part of $y_0$ and each recorded evaluation reads a coordinate of $l$. Thus it is a definition solely on the label spaces. It is an affine closed subset when nonempty.

**Claim.** Given the original side data $R(x),C(y),F(A),Y(I,i),D_i(p),Q(p)$, the fresh label $Y(J,j)$ has law $\nu$. Given also this fresh label, the fresh derivative $D_j(p)$ has the uniform law on $\mathcal K(Y(J,j),\pi(p))$ (Haar on its translation space). The original derivative need only satisfy
$$
                        D_i(p)\in\mathcal K(Y(I,i),\pi(p)).         \tag{13}
$$

To prove this claim, the fresh draw is independent before forming its derivative, with the index collision costing $o(1)$. For every recorded equality the corresponding constraint on the derivative holds identically, for either the original or the fresh label. For any fixed finite $b$ we show that the conditional expectation of the sign of $b\cdot D_j(p)$ is zero where $b$ is unrecorded.

Exclude the top $m$ frequencies of the distribution of $\ell_b(j)$ in each finite instance. For any fixed private test $|d|\le1$, the average over the fresh draw restricted by this exclusion equals a function of $p$ of the form
$$
 U(p)=\mathbb E_j 1_{\rm outside}\,d(Y(J,j))
                (-1)^{b\cdot Q(j)+\ell_b(j)(p)}
      =\sum_\xi c_\xi\chi_\xi(p),
$$
with $\sum|c_\xi|\le1$ and $\max |c_\xi|\le1/(m+1)$. For the marginal of $p$ used here, uniform except for a uniform zero site $I$, any nontrivial character has absolute mean at most $1/L$. Consequently
$$
                       \mathbb E|U(p)|^2\le 1/(m+1)+1/L.          \tag{14}
$$
This bounds the pairing with any unit-bounded old-side test, even one containing the actual mark. In the limit send $m$ to infinity. Any additional listed frequency not among the union of the top lists has zero probability of equality outside that union, by the same atom bound and countability. Testing against continuous cylinders and using the recorded bits proves the asserted conditional Fourier rule.

For each label the set of recorded $b$ is a subspace up to null events, by closure of the list under sums, and the recorded equations are compatible almost surely by the actual fresh derivative. The Fourier rule just proved gives the stated uniform law. Equivalently, on each finite prefix the conditional distribution is uniform on the affine space cut out by all its recorded equations, by finite Fourier inversion. Its support is exactly (12), since every finite prefix of a point in (12) then has positive probability. The original constraint (13) is immediate. The original derivative need **not** have this uniform law. Conditioning $p$ to vanish on the original site could add equations. This is why the support formulation is used.

## 7. Transferring positive mass by support, not by absolute continuity of the old derivatives

For fixed row and column labels $r,c$ put $l=\pi(r)+\pi(c)$, and for a private label $y_0$ define the nonnegative function on $E$
$$
   h_{r,c,y_0}(q)=
        \mathbb E_{U,T} g(r,c,
           \mathcal S(l+\pi(h),q,U),y_0,T),                       \tag{15}
$$
where $\pi(h)$ is the private frequency label recorded in $y_0$. Under the **original single-cell** marginal, by §3 and the conditional expectation property of $G$, we have
$$
   \mathbb E[F(A)\mid R(x),C(y),Y(I,i),Q(x+y+i)]
        = h_{R(x),C(y),Y(I,i)}(Q(p)+D_i(p)).                      \tag{16}
$$
In particular the right side is strictly positive almost surely on $F(A)=1$.

For each $r,c$ define
$$
  H_{r,c}(q)=\int \nu(dy_0)
       \int_{\mathcal K(y_0,l)} h_{r,c,y_0}(q+d)\,d\lambda_{y_0,l}(d)
$$
where the inner probability is the kernel of §6. All assertions may be restricted to the almost-sure laws. The claim of §6 and $Q(z)=Q(p)+D_j(p)$ show that (11) reads
$$
                        \mathbb E F(A) H_{R(x),C(y)}(Q(p))=0.     \tag{17}
$$

Here is the key support step. For fixed typical $r,c$, let $N_{r,c}=\{q:H_{r,c}(q)=0\}$. By nonnegativity and Fubini, for $\nu$-almost every $y_0$ we have
$$
              \int_{N_{r,c}}h_{r,c,y_0}(q+d)\,d\lambda(q)=0      \tag{18}
$$
for almost every $d$ in the fresh conditional law. The left side is continuous in $d$. Indeed translations are continuous in $L^1(E,\lambda)$ by approximation with finite-coordinate functions, even when (15) is merely measurable. Consequently (18) holds for **every** $d$ in the support (12). The original private label has law $\nu$ independently of $r,c$ by §3. Hence (18) holds at $y_0=Y(I,i)$, $d=D_i(p)$ by (13). This use of support is measurable, for instance by expressing failure as positivity of the conditional integral over $d$ of the nonnegative continuous left side.

By (8), $Q(p)$ is Haar independently of $R(x),C(y),Y(I,i),D_i(p)$. Therefore almost surely
$$
 H_{R(x),C(y)}(Q(p))=0\quad\Longrightarrow\quad
               h_{R(x),C(y),Y(I,i)}(Q(p)+D_i(p))=0.
$$
This implication does not condition (8) on the mark. Equation (16) now contradicts (17), since the mark has positive limiting mass.

## 8. Conclusion and audit boundaries

Subject to the cited projection input, this proves the proposed positive return in §1. The proof passes from the finite model to compact labels only after fixing countably many functions. The two tilts in §5 are bounded for fixed parameters but not uniformly so. The conclusion is qualitative at each fixed density, with no claimed polynomial dependence or optimal exponent.

In particular the candidate yields $\inf_{d,L}\alpha_1(2^d-1,L)=0$ and hence $\Delta=0$ by [one diagonal (1)](one-diagonal.md). This last implication uses the earlier finite transfer on *all* product factors, including its bounded-order comparison input. The ordered result implies the corresponding positive-density conclusion on unordered blocks by the orientation pullback of that note. These implications are for products of binary projective Steiner tables, not for arbitrary Steiner systems or general linear triple systems. The full proof chain should be reviewed independently before relying on this conclusion.

