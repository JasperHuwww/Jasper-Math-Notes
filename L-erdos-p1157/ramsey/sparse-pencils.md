# Sparse group readings on all binary pencils at once

[Proof and application conditional on grouped transversals, provisional]

## 1. Sampling and prediction error

Use the four-colour setting of [grouped transversals (12)](grouped-transversals.md) with arbitrary fixed $q$ and let $\eta=\eta_q$. Sample a uniform actual transversal, an external base point $h$, then a state $w$ in that fibre according to its actual proportion $\pi_w=|H_w|/b$. Denote this sample by $\omega$. Let $a_i(\omega)$ be the conditional fraction of points in $H_w$ lying in the true neighbourhood of the transversal colour at hit $i$, and put $A=\mathbb E_\omega\prod_i a_i$. We have
$$
                                 A\ge\eta^4.                            \tag{1}
$$
In fact in each good sample before drawing $w$ the witnessing class contributes at least $\pi_w(\eta/\pi_w)^3\ge\eta^3$. Such samples have probability at least $\eta$. This uses the common-class result, since the unconditional three fractions alone would not justify (1).

Let $s$ be the exact sail count divided by $M(M-1)(M-3)b^3/6$. Suppose that given $\omega$ we have three predicted membership events, each based on its own group reading of a uniform actual centre in that class. Let $r$ be the sum of the three expected probabilities of symmetric difference from the true events, in the sample law above. In particular $r\le3e$ for the ordered colour predictor with mean error $e$ in grouped transversals §9. Let $a_i'$ denote predicted fractions, $A'=\mathbb E_\omega\prod_i a_i'$. Then $|A-A'|\le r$ by telescoping and $s$ differs from the predicted simultaneous probability by at most $r$ by the union bound.

## 2. Checking the group estimate and transferring it

I checked [the GL(n) transfer note, deduction B](../../gln-reading/1157-transfer.md) as follows. Given $\omega$, let the three readings have the law of $X,Y,Z=(XY)^{-1}T$ where $X,Y$ are independent uniform on a finite group and $T$ is independent with law $\nu$. Allow all these group data to vary with $\omega$. Set
$$
 \beta=\max_{\rho\ne 1}\frac{\|\mathbb E_\nu\rho(T)\|_{\rm op}}{\sqrt{d_\rho}},
 \qquad D=\mathbb E_\omega\beta^2
$$
over unitary irreducibles of degree $d_\rho$, with empty maximum zero. Conditional on $T$ the three readings are pairwise independent uniform. Thus the error from the product of means consists of the product of the three centred functions $f_i$ alone. The conditional expectation of that product given $T$ is the normalized convolution $f_1*f_2*f_3$ evaluated at $T$ in that order. With $\widehat f(\rho)=\mathbb E_x f(x)\rho(x)$, inversion and the trace inequality bound its $\nu$-average in absolute value by
$$
         \sum_{\rho\ne1}\frac{\|\mathbb E_\nu\rho(T)\|_{\rm op}}{\sqrt{d_\rho}}
                      \prod_{i=1}^3 z_i(\rho),
         \qquad z_i(\rho)=\sqrt{d_\rho}\|\widehat f_i(\rho)\|_{\rm HS}.
                                                                         \tag{2}
$$
Indeed the trace has the three transforms in order followed by the adjoint of the last matrix, with factor $d_\rho$. Use Hilbert–Schmidt on the first three and operator norm on the last. Plancherel gives $\sum z_i^2=a_i'(1-a_i')$. Apply Cauchy to two factors and bound the third supremum by its Euclidean norm. This gives the proposed bound $\beta\sqrt{\prod_i a_i'(1-a_i')}$. Cauchy over the original samples now gives
$$
    s\ \ge\ A'-\sqrt{D A'}-r
       \ \ge\ \frac{\eta^4-D-3r}{2}.                                   \tag{3}
$$
The second step is Young's inequality and (1). For exact readings $D\le\eta^4/4$ gives $s\ge\eta^4/2$ by the first step. For small errors a sufficient explicit condition is $D+9e\le\eta^4/2$, giving $s\ge\eta^4/4$. The same proof allows conditional joint reading laws with total variation error. Charge that error once to the intersection and once to each of the three means before using the exact model.

There is also a localization statement. If $s+2r\le\eta^4/2$, the mean of the sum in (2) is at least $\eta^4/2$. For $\gamma=\eta^4/16$, removing terms for which **any** of the four factors (the normalized matrix norm or one of the $z_i$) is below $\gamma$ costs at most $4\gamma$ per sample, by Cauchy on the remaining factors and their bounds above. The whole sum is at most 1. Thus on at least $\eta^4/4$ of the sample mass there is one common nontrivial representation of dimension at most $\gamma^{-2}$ with all four factors at least $\gamma$. This does not select one representation for all samples.

## 3. One small simultaneous model

The independent-copy construction of the GL(n) note works without binary geometry. Here all the needed pencils can instead share a **single noise variable per point**. We also specify compatible Latin tables and colour rules.

Take $K=\mathbb F_{2^\ell}$ of order $Q$ and $G=(K^3,+)$. For independent uniform $u,v\in K$, take $T=(u,v,uv)$. For a character indexed via the absolute trace by $(a,b,c)$, the expectation is
$$
      \mathbb E_{u,v}(-1)^{\operatorname{Tr}(au+bv+cuv)}.
$$
For $c=0$ it vanishes unless $a=b=0$. Otherwise summing first over $v$ leaves only $u=b/c$, giving absolute value $1/Q$. Thus $\beta=1/Q$. The support of the noise is a fraction $1/Q$ of $G$.

At each base point $p$ of the nonzero binary $k$-space let a uniform point in its fibre consist of a uniform binary-linear map
$$
                 L:\mathbb F_2^k/\langle p\rangle\longrightarrow G
$$
and independent uniform $u,v$, with an optional padding bit. A line through $p$ corresponds to a nonzero quotient vector $x$. Its reading is
$$
                            R_x=L(x)+T.                                 \tag{4}
$$
A pencil of three lines in one Fano plane corresponds to $x,y,x+y$ with $x,y$ independent in the quotient. Conditional on the noise, $R_x,R_y$ are independent uniform, and $R_x+R_y+R_{x+y}=T$. This realizes precisely the required law for every such pencil at once. Its support is only a $1/Q$ fraction of the cube. For three independent quotient directions the conditional joint law is uniform. There are $3\ell(k-1)+2\ell$ bits before padding. In particular the reading-law model has logarithmic fibre description length in $M$ for fixed $Q$.

For every incidence extend its nonzero quotient vector to a basis. Recoding the actual fibre as the reading followed by the values of $L$ on the remaining basis vectors, $u,v$ and any padding is a bijection. On each base line impose binary sum zero in the three recoded fibres, using each point's incidence-specific bijection. This gives a full Latin table with the three readings summing to zero. More generally one can impose any full Latin table on the readings and, for each compatible triple of readings, any full Latin table on the remaining strings. Thus any four-colouring depending on the base line and the three incident readings admits a perfect predictor from one reading and the other input. The two inputs determine the third reading, without determining any of its unused data from the readings alone.

Consequently as $k$ grows, already any fixed $Q\ge2/\eta_1^2$ suffices for $\Omega(M^3 b^3)$ monochromatic sails by (3). One may let $Q$ grow arbitrarily, in particular with the support fraction tending to zero. Multiplying the model by $q$ private states with the same reading law in each state also works when the predictor satisfies (3). For example the selected table can be a Latin table on pairs (state, reading) using a product uniform law on those pairs. To obtain a full Steiner system in the single-state model choose the padding so the exponent of $b$ is odd, and fill each fibre with one common extra point as in [Steiner stars §1](steiner-stars.md). Internal colours do not affect the count. The conclusion is for the specified reading rules or small prediction error, not for all colourings of this lift.


## 4. Finite checks

The [checker](check_sparse_pencils.py) verified all 4,676 nontrivial binary characters for field degrees 1 through 4, 5,376 pencil atoms with multiplicities in quotient dimension three over the two-element field, and 4,116 Latin recoveries with independently chosen incidence addresses. It also checked 3,069 augmented affine flags for [masked transversals §3](masked-transversals.md). No nonabelian Fourier code is needed for this particular realization.

