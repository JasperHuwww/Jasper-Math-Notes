# Averaging the actual support tests along cycle sums

[PROOF, provisional. The finite inequalities in §§1–2 and obstructions in §§6–7 are independent of inverse theorems. The analytic application in §§3–5 is conditional on the cited local proofs and literature.] This is a second way to simplify [the mixed four-position argument](../horizontal-mixed.md). It uses the ordinary comparison of [record scores §§2–3](horizontal-record-scores.md) with one translation added. It avoids both high-order graph comparisons of extra readings and the strong coarse/fine approximation of those readings at a vertex. The graph uses the actual support indicators. Higher degree is confined to a weak approximation at a single cell and the corresponding restriction input. The mixed numerical threshold is unchanged.

## 1. A finite comparison with a common reference law

Fix a graph $J$ on $n$ vertices with edge classes $E_1,\ldots,E_j$, independence number $\alpha$ and $j\ge2$. All variables here are finite. One may first fix any common projected parameters and then average. Let $V$ be a finite abelian group, $L\le V$, $o$ an ordinary record, $D(o)\in[0,1]$ a flag and $v\in V$. Each copy has a law $P_h$ of $(o,v)$. Suppose $Q$ is invariant under every $(o,v)\mapsto(o,v+\ell)$ for $\ell\in L$. Set $\delta_h=\|P_h-Q\|_{\rm TV}$ with the half-$\ell^1$ convention.

On all pairs define actual support functions $U_{ih}(o,v)\in[0,1]$. Assume
$$
     U_{ih}(o,v)=U_{i1}(o,v+\ell_{ih}),\qquad \ell_{ih}\in L .      \tag{1}
$$
In fact equality of the $L$-orbit averages suffices. The common mean is denoted by $w_i$ on each orbit at fixed $o$. Let $a_i(o,v)\in[0,1]$ be any first-copy test. Use the signed function
$$
    G_i=j a_i^{j-1}U_{i1}-(j-1)a_i^j,\qquad
    B_h=\mathbb E_{P_h}D \sum_{ik\in E_h}U_{ih}U_{kh}.
$$
Write $\mathcal B=(o,v+L)$ and put
$$
             Z=j\sum_i\mathbb E_Q D\,
                      {\rm Cov}_Q(a_i^{j-1},U_{i1}\mid\mathcal B).
$$
Then
$$
 \boxed{\quad
   \mathbb E_{P_1}D\left(\sum_iG_i-\alpha\right)
        \le \sum_h B_h + Z + n\left(j\delta_1+\sum_{h=2}^j\delta_h\right) .
       \quad}                                                     \tag{2}
$$
One can keep the smaller exact error in (4) below. In particular the TV error in (2) is independent of the number of edges and the size of the record alphabet.

Let $R_h(o,v)$ be the expected minimum number of vertices to delete from a set selected independently at probabilities $U_{ih}(o,v)$ to leave it independent in class $h$. Then $0\le R_h\le \sum_i U_{ih}\le n$. Under $Q$ draw all $v_h$ independently on the orbit, using a common $\mathcal B$. At each input select the vertices with fresh independent coins at these probabilities. The expected size of the intersection conditional on $\mathcal B$ is $\sum_i w_i^j$. After classwise deletions the intersection is independent in $J$ and the loss is at most the sum of all the deletions. Thus
$$
       \mathbb E_Q D\left(\sum_i w_i^j-\alpha\right)
                                      \le \sum_h\mathbb E_Q D R_h . \tag{3}
$$

Subtract $D R_1$ on the left before comparing to $P_1$. At each orbit,
$$
 \begin{aligned}
 \sum_i \mathbb E_Q(G_i\mid\mathcal B)
   &=\sum_i w_i^j+ j\sum_i {\rm Cov}_Q(a_i^{j-1},U_{i1}\mid\mathcal B)\\
   &\hspace{8mm}-\sum_i\mathbb E_Q\left[
      w_i^j-j a_i^{j-1}w_i+(j-1)a_i^j\mid\mathcal B\right].
 \end{aligned}                                                    \tag{4}
$$
The last bracket is nonnegative by convexity. To transfer $D(\sum G_i-\alpha-R_1)$ at cost $jn\delta_1$ one must bound its range. A large deletion count can coexist with negative $G_i$ at some vertices, but for each $i$
$$
                 -(j-1)(1-U_{i1})\le G_i\le U_{i1}.
$$
Indeed at $U=0,1$ this follows from $0\le a\le1$ and the tangent bound at 1, and both sides are affine in $U$. Also $R_1\le\sum_i U_{i1}$ by deleting all selected vertices. Thus $\sum G_i-R_1$ lies in $[-(j-1)n,n]$. Inserting $-\alpha$ and the flag preserves the interval of width $jn$ after translation since it contains zero. Transfer this test to $P_1$ and each $D R_h$, $h>1$, to $P_h$. Since $\mathbb E_{P_h}D R_h\le B_h$, (2) follows.

For invariant $a_i$ on each orbit the covariance is zero. In general only its signed sum is needed. With an independent uniform $\ell\in L$,
$$
 Z\le \frac j2 \sum_i\mathbb E_{Q,\ell}
              D\,|a_i(o,v+\ell)^{j-1}-a_i(o,v)^{j-1}|.            \tag{5}
$$
This is the independent-copies formula for covariance and $|U_{i1}(o,v+\ell)-U_{i1}(o,v)|\le1$. All factors in (4)–(5) are taken under the same reference law.

## 2. How small the translation subgroup can be

Use the alternating chart of [horizontal coupling §2](../horizontal-coupling.md) at the projected parameters of a single pattern. Write the restricted whole central group as $V=T\times P$, and $K=K_T\times K_P$ for the correction subgroup. The diagonal sum at vertex $i$ in copy $h$ is
$$
                2v+2e_{i,h}+B(a,d_i)-B(b,d_i).                  \tag{6}
$$
The ternary part is common to all copies. For the other part orient edges both ways and put $c_{ik}=B(d_i,d_k)_P$ with $c_{ki}=-c_{ik}$. In class $h$ the corrections satisfy $e_{k,h,P}-e_{i,h,P}=c_{ik}$. They are free up to a common shift on each connected component of $(V(J),E_h)$, including isolated vertices. Such shifts in $K_P$ preserve the true edge equations and the three-free-input law, the common ternary part and the ordinary comparison after §3 below. They may change the actual extra readings, which must be recomputed.

Define $L\le K_P$ to be generated by the oriented sums of $c$ around all cycles in the **union** graph $J$, viewed inside $V$ with zero ternary part. Pick a spanning forest and integrate $c$ on its paths, starting at zero on each root, to get $p_i\in K_P$. Then
$$
                c_{ik}-(p_k-p_i)\in L
$$
on every edge, and the nonforest differences generate $L$. Consequently $e_{i,h,P}-p_i$ is constant modulo $L$ on each class component. Subtract its value at one root of each such component from all corrections there. The adjusted corrections now satisfy $e_{i,h,P}\equiv p_i\pmod L$ for every $i,h$. In particular (1) holds by (6) at fixed ordinary atom with $\ell_{ih}=e_{i,h,P}-e_{i,1,P}$. Only the same extra unary at the same projected cell is involved.

Conversely, if all adjusted corrections agree modulo a subgroup $L'$ vertex by vertex across copies, the common residues integrate $c$ modulo $L'$ on every edge. Every oriented cycle sum is in $L'$. Thus $L$ is the smallest possible subgroup for this simultaneous congruence, without claiming necessity for particular tests. For $s$ connected components of $J$ and exponent dividing $D_0$ on $P$,
$$
                  |L|\le D_0^{\,|E(J)|-n+s}.                       \tag{7}
$$
All single-class cycles already have sum zero. If all cycle sums vanish one can take identical corrections, even when $K_P$ is large. In that case no invariance of $a_i$ is required.

## 3. Obtaining the common law from ordinary tests

Include in $o$ the ordinary $H$ flags at all positions and every ordinary reading used to evaluate a vertex support. At a fixed atom the latter is a unary of (6), extended by a common rule on unattained inputs. The law $P_h$ of $(o,v)$ in copy $h$ uses the adjusted corrections. Force the actual symbol on each diagonal and on both orientations of edges in $E_h$. Keep the single substitute symbol at other edges as in [record scores §2](horizontal-record-scores.md). All local polynomial tests retain the actual input pair. The projected pattern is fixed here, the central variables $v,z_1,\ldots,z_n$ are independent uniform, and $P_h$ includes averaging the $z_i$.

One can use the average of $P_1$ under $v\mapsto v+\ell$, $\ell\in L$, for $Q$. More directly let $P_*$ be the ordinary first ideal law including $v$, and take $Q$ to be its orbit average. The ordinary energy argument of [record scores §3](horizontal-record-scores.md) can enforce
$$
       \mathbb E_{\rm proj}\max_{h,\,\ell\in L}
           \|{\rm shift}_{\ell}P_h-P_*\|_{\rm TV}\le \delta+o(1)    \tag{8}
$$
for any fixed tolerance $\delta>0$. Consequently the projected mean of $\max_h\delta_h$ is at most $\delta+o(1)$ for the latter choice of $Q$. Indeed translate both sides back and average in $\ell$. The first choice would also work with twice the error.

Here is the additional check for (8). Reparametrize $v$ after the shift. Both input axes acquire the same extra translation $-\ell\in K_P$ at every vertex, the symbol differences stay unchanged, and the ordinary input quadratics see only translations in $K$. Ordinary partner arguments shared within a law stay identical. For a fixed record atom a bounded function of $v$ still tests the error as in record scores (4). All three ordinary differences, the fully polynomial comparison, and the $U^3$ lower bound on failure apply unchanged. One may choose the worst translation for each projected parameter before the failure pigeonholing. The translations disappear from the norm of the target and its same-form partners before freezing any parameters. Thus no new alphabet or energy indexed by $L$ enters the increment. The same check applies to the component adjustments of §2. For the ideal flag lower bound use zero shift. This argument needs the ordinary restriction and energy inputs of [horizontal coupling §§3–5](../horizontal-coupling.md). It does not assert exact invariance of the actual unaries under any nontrivial translation.

## 4. Finding a tangent at one projected cell

Use [horizontal mixed §§1–3](../horizontal-mixed.md) with $2\le j\le3$ and $\sigma=\alpha/n$. The nonternary modulus $D_0>1$ is prime to six. At the cell we have an ordinary indicator $A$ with $\mathbb E A(f-\sigma)>\eta$. Retain the original plus and minus supports at each pivot $d$, the type-list cutoff $\rho=\eta/(100q)$, $q$ bounding the type counts, and the box accuracy $\xi$ from that proof. The actual indicator $U_d$ of a nonempty overlap satisfies
$$
     \mathbb E A\prod_d U_d \ge \sigma\mathbb E A+\eta-2jq\rho.   \tag{9}
$$
This follows by the same two losses of $q\rho$ per pivot, since $0\le f\le1$. In particular the supports and their bounded lists are fixed before anything below.

Take the complete ordinary record $o_d$ needed for $U_d$. If the extra sum at this pivot has ternary and remaining arguments $(t,y)$, write $U_d=g_{d,o_d,t}(y)$. Use the actual truth table for every $o_d$ and set $g=0$ at the empty plus list. Also put
$$
     m_{d,o,t}(y)=\mathbb E[A1_{\{o_d=o\}}\mid (w_d)_T=t,(w_d)_P=y].
$$
Bound the number of records at each pivot, and each ordinary expansion length including $A$, by $B\ge1$. At this original cell, uniformly for each $d,o,t$ and bounded real $\psi$ on $P$,
$$
        |\mathbb E_y m_{d,o,t}(y)\psi(y)|
                                  \le B\|\psi\|_{U^3(P)} .        \tag{10}
$$
Indeed at the pivot's own coordinates $w_d=u+v$ up to fixed offsets. First fix both ternary inputs consistent with $t$. In $P$ average the independent uniform inputs with the test of $u+v$. For every term of the ordinary expansion, difference in the kernels of $u,v,u-v$, respectively. The changes on $u+v$ are units $1,1,2$ up to signs. The three differences also remove the joint quadratic. Average over the ternary inputs. The bound is independent of the number of ternary values.

For each $d,t$ choose **one** polynomial partition $\mathcal P_{d,t}$ on $P$ so all $g_{d,o,t}$ and $m_{d,o,t}$ have residual of $U^{j+2}$ norm at most $\epsilon$ after projection onto this partition. Here choose $\epsilon$ in advance so that
$$
      j B^{2j+2}\epsilon\le\rho,\qquad
      j B\sqrt{B\epsilon}\le\rho .                                \tag{11}
$$
The weak energy argument suffices. Each residual exceeding $\epsilon$ gives by [phase descent (1)](../phase-descent.md) a primary polynomial list of degree at most $j+1$ with a correlating phase. Refining by it increases the sum of squared projection norms by a fixed positive amount. The sum is bounded by $2B$. Thus for each $t$ the list length is bounded by a common function of $B,\epsilon,D_0,j$ only. These are cubic lists at $j=2$ and quartic lists at $j=3$. They need not be common across ternary values.

Write bars for projection onto this partition. For each of the $m$ functions,
$$
             \|m-\bar m\|_2^2=\mathbb E m(m-\bar m)
                      \le B\|m-\bar m\|_{U^3}\le B\epsilon         \tag{12}
$$
by (10) and monotonicity of the Gowers norms. Define $a_d=\bar g_{d,o_d,t}(y)$ at the actual inputs. The product test at the single cell satisfies
$$
    \left|\mathbb E A\left(\prod_d U_d-\prod_d a_d\right)\right|
                                                      \le \rho .  \tag{13}
$$
Telescope one extra unary at a time, expanding the ordinary record choices and $A$. At fixed ternary inputs the other extra readings, including earlier projections, are bounded unaries of their own forms. Together there are three ordinary forms and $j$ extra forms from [horizontal product (5)](../horizontal-product.md) with pairwise unit determinants in $P$. The $j+2$ kernel directions for every other form remove all these unaries and every ordinary quadratic. The target costs at most $\epsilon$. Expanding at most $B^j$ record choices and at most $B^{j+1}$ terms per choice is covered by (11). There is no expansion of a polynomial partition into its atoms here.

Hölder with measure $A$ selects a pivot $d$ with $\mathbb E A a_d^j\ge \mathbb E A\prod_{d'} a_{d'}$. At this pivot set
$$
                     G=j a_d^{j-1}U_d-(j-1)a_d^j .
$$
For each fixed $o,t$ orthogonality gives $\mathbb E_y\bar m\,\bar g^{\,j-1}(g-\bar g)=0$. Thus by (12), (11) and summing the records,
$$
 \left|\mathbb E A(G-a_d^j)\right|
   \le j\sum_o\mathbb E_t
       \left|\mathbb E_y (m-\bar m)\bar g^{\,j-1}(g-\bar g)\right|
   \le jB\sqrt{B\epsilon}\le\rho .
$$
In particular (9) and (13) give
$$
        \mathbb E A(G-\sigma)\ge \eta-2jq\rho-2\rho\ge.9\eta.       \tag{14}
$$
The extra density $m$ in the weak partition is important. Orthogonality under uniform $y$ alone would not justify dropping the weight $A1_{\{o_d=o\}}$ or conditioning on the ordinary record.

## 5. The graph stage, keeping actual positions

Apply the strong **plus-box** approximation of [horizontal mixed §3](../horizontal-mixed.md) to the single signed function $G\in[-(j-1),1]$, starting with $A$ and the ordinary plus-list data. Equivalently approximate $(G+j-1)/j$ to errors divided by $j$ and undo the rescaling. Use the same absolute errors for $G$ as in that proof. Its coarse projection $G_0$ has the same upper bound 1, and is zero on the empty-list event. Thus by (14) the ordinary indicator
$$
            H=1_{\{\text{plus list}=S,\ G_0>\sigma+\rho\}}
$$
has mean at least $d_{\min}=\eta/(10\cdot 2^q)$ for some fixed nonempty list $S$. Pigeonhole the pivot and list as in the original argument. This is the only strong approximation of the additional function here. It uses ordinary plus-box tests, independently of the size of the private lists in §4.

Run the ordinary chart construction of §3 with $\delta\le\rho\beta/(32j)$ and sufficiently small for the flag lower bound. Keep the two successive limits and the true-count controls. Protect the original support box errors and the two errors of the plus approximation to $G$. Impose the primary restriction on the weak polynomial lists of §4 in the chosen pivot at every retained ternary sum. One may use the existing stronger restriction along $K_P$. The only use of this invariance is to make the test $a_i$, evaluated using the first-copy diagonal, invariant along $L$ at fixed ordinary atom. The ternary part is unchanged, and the shift of the remaining sum in (6) is $2\ell$. The coefficients used to evaluate a projected unary are the original ones, without recomputation. In particular $Z=0$.

At the first copy the individual signed $G_i$ are genuine diagonal evaluations. The three-direction plus-box estimate against the ordinary $H$ flags in [horizontal mixed (9)](../horizontal-mixed.md) is unchanged. The new translations are in $K$, the vertex marginal is uniform, and the ordinary substituted symbols have the same linear parts. Consequently, with $D$ the all-$H$ flag and expectations including projected parameters,
$$
         \mathbb E_{P_1}D(\sum G_i-\alpha)
                     \ge 15n\rho\beta/16-o(1).
$$
For each $B_h$ use only the edges in $E_h$, with their two true matched slots and two true crossed slots. The common nonempty list $S$ and the two actual support indicators permit an allowed ordered pair of matched types for every crossed pair by [horizontal incidences (1)](../horizontal-incidences.md). The true three-input law and four box replacements give as in [record scores §4](horizontal-record-scores.md)
$$
             \sum_h B_h\le |E(J)|q^2\rho^{-4}(4\xi+o(1))
                                          < n\rho\beta/8+o(1).
$$
The total discrepancy term in (2) is at most $n(2j-1)\delta+o(1)\le n\rho\beta/16+o(1)$. This contradicts the preceding lower bound. The same proof allows a positive signed average $Z$ below $3n\rho\beta/4$ by a fixed margin, provided all other hypotheses are retained.

This recovers the mixed upper comparison under the cited inputs. No graph comparison needs a $U^5(P)$ error on the extra reading or protection of its 32nd power. No uniformity norm of such a residual is used after changing the cell. The restriction of high-degree polynomials, the strong plus approximation, ordinary whole-centre comparison, conditional true-count bounds and the box inverse inputs remain. In particular this does not remove all quartic inputs at three pivots or give a numerical domination ratio for actual ambient counts.

## 6. A covariance obstruction on a genuine alternating chart

Take $j=2$, $J=K_4$, $E_1=\{12,34\}$ and the remaining edges in $E_2$. Let $P=\mathbb F_5$, $K_P=P$, ternary corrections zero, projected vectors the four coordinate vectors of $\mathbb F_5^4$, and both origins zero. Put $e_{i,1}=0$ and $(e_{i,2})=(0,2,-2,0)$. Define the alternating form on coordinate pairs by $c_{ik}=e_{k,h}-e_{i,h}$ on class $h$. This meets all class equations and the incident differences are independent. The oriented triangle $123$ has sum $-2$, so $L=P$.

Take constant ordinary readings and flag one. At the first two values $v=0,1$ select vertices $1,3$, at $v=2,3$ select $2,4$, and at 4 select none. These unaries of $v$ are unaries of the actual first diagonal sum $2v$. In the second copy the shifts in (1) now give $1,2$ at $0,1$ and $3,4$ at $2,3$. Both classes are free of their own selected edges and both laws equal the same invariant $Q$. But for $a_i=U_{i1}$ the left of (2) is $8/5-1=3/5$, while all edge and TV costs vanish. Here $Z=48/25$. This disproves deletion of the covariance or an equivalent error for arbitrary tangent tests, even with compatible alternating shifts. It does not construct an ambient mark whose plus and minus models realize those unaries.

## 7. Sharpness of the degree in the single-cell argument

[PROOF, self-contained finite-field obstruction.] At $j=2,3$ the degree $j+1$ in §4 cannot be lowered to $j$ for the implication from a product of general supports to a large tangent integral. This is a local statement about the test family. There is no realization of an extremal group table asserted here.

Take a fixed prime $p\ge5$, $P=\mathbb F_p^m$, $k=j+1$ and
$$
       \Phi(x)=\sum_{b=1}^m x_b^{\,k}.
$$
Use independent uniform $u,v$ and the forms
$$
 u,\quad v,\quad u-v,\qquad
 w_1=u+v,\quad w_2=u-2v,\quad w_3=v-2u
$$
truncated to the first $3+j=k+2$. Use zero translations and trivial ternary data. Let $A$ require $\Phi=0$ at the first three forms, and let $U_d=1_{\Phi(w_d)=0}$ on each extra form. Then
$$
       \mathbb E A\longrightarrow p^{-3},\qquad
       \mathbb E(\prod_d U_d\mid A=1)\longrightarrow p^{-(j-1)}.   \tag{15}
$$
In fact the $k$th powers of the $k+2$ forms as binary forms have rank $k+1$ and any $k+1$ are independent. This is the Vandermonde determinant on distinct projective points, since the nonzero binomial coefficients are units at $p>k$. The vector of these powers at one coordinate spans the corresponding hyperplane as the inputs vary. Indeed any annihilator vanishes as a polynomial because both variable degrees are below $p$. Its support includes zero. Convolution over $m$ independent coordinates converges to uniform on that hyperplane, since every nontrivial character there has one-coordinate average of modulus strictly less than one. The unique relation has all coefficients nonzero, proving (15).

Allow $a_d$ to be any $[0,1]$ function of bounded-complexity ordinary data, including arbitrary unary colours on the original three axes, joint quadratic readings, and any bounded list of degree-at-most-$j$ polynomial readings on $w_d$. Even arbitrary joint polynomials of degree at most $j$ on $(u,v)$ in place of the last readings are allowed. Use fixed bounds as $m$ grows. Then uniformly for these tests
$$
    \limsup_{m\to\infty}
       \mathbb E\big[j a_d^{j-1} U_d-(j-1)a_d^j\mid A=1\big]
                                                      \le p^{-j}. \tag{16}
$$
To see this, for $\gamma\ne0$ the order-$k$ Gowers norm of $x\mapsto e_p(\gamma\Phi(x))$ satisfies
$$
  \|e_p(\gamma\Phi)\|_{U^k}^{2^k}
          =\left(1-(1-1/p)^{k-1}\right)^m.
$$
The mixed $k$th derivative is a sum of products of $k$ increments with coefficient $\gamma k!$. Integrate the last increment first. By character expansion $1_{\{\Phi=0\}}-1/p$ has $U^k$ norm tending to zero. Expand $A a_d^{j-1}$ into ordinary unaries and joint phases of degree at most $j$. Three directions killing the three ordinary forms each change $w_d$ by a unit. Repeat a direction as needed for $k$ differences. The resulting integral with $U_d-1/p$ tends to zero uniformly in the chosen expansion at fixed complexity. The tangent at any $a_d$ lies below $(1/p)^j$ when evaluated at $1/p$, proving (16). Equality in the limit is attained by the constant $a_d=1/p$.

Thus (15) exceeds (16) by a factor $p$, despite allowing arbitrary original unary colours. For the older product replacement the same example works if each extra unary is replaced by its conditional mean on a bounded list of degree-at-most-$j$ polynomials of that input. Its $L^1$ distance to $1/p$ tends to zero by testing the residual $1_{\{\Phi=0\}}-1/p$ against the sign of the projected deviation, a bounded combination of lower-degree phases. The replaced product therefore has conditional mean tending to $p^{-j}$. It does not show that every route to a four-position theorem requires high-degree inverse theory.

[Exact checks](check_horizontal_orbit_transfer.py) cover 192 fractional orbit comparisons with two or three classes, nonuniform laws and actual minimum deletion costs, the $3/5$ obstruction of §6, and 960 random graphs over cyclic groups of orders 5, 25 and 35. They check the power ranks with every single coordinate omitted for six primes and both values of $j$. Exact convolution at $p=5$, $m=24$ gives conditional product probabilities approximately $.200000004$ and $.052647727$ respectively, with limits $1/5$ and $1/25$. No approximation to an inverse theorem is used in those tests.
