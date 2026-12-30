# Positive return after conditioning the middle fields on unary data

[PROOF, provisional hand proof for priority independent audit] The return argument itself is elementary apart from ordinary probability on countably generated spaces. It does not need the box inverse theorem. The final reduction of a possible obstruction uses the structural results above. The two middle factors are conditioned on all ordinary unary information and singleton data. This note does **not** condition them on arbitrary bilinear phases.

## 1. Statement

Consider either the actual binary projective law with growing minimum order and $\sum 1/b_i\le C$, or the one-diagonal finite test with $L,a\to\infty$ and $L/a\to0$. Use a common Boolean mark $F$ of density bounded below. Work in a limit of such instances, with the bounded-sequence convention of [common unaries §3](common-unaries.md). Let $\mathcal U$ be the closed span on a single cell of
$$
                      A(r) B(c) D(s) e(J,t),                     \tag{1}
$$
where $r,c,s$ are its **actual** row, column and symbol, and $J,t$ are its own full diagonal data. All four factors are bounded and may vary along the sequence. Let $G$ be the projection of $F$ onto $\mathcal U$, a $[0,1]$-valued conditional expectation. Then in the limit
$$
              \boxed{\quad \mathbb E F(A)F(D)G(B')G(C')>0 .\quad}  \tag{2}
$$
Here $A=(x,y),D=(u,v),B'=(u,y),C'=(x,v)$ with common middle symbol. All cell marginals agree. We use letters $A,B,D$ also for generic functions when the argument is a single word.

The same proof works with **any** $[0,1]$-valued $G\in\mathcal U$ satisfying $\mathbb E FG>0$. This includes the stated choice since $\mathbb E FG=\mathbb E G^2\ge(\mathbb E F)^2$. Existence of a bounded representative of the projection follows by clipping and diagonalization as in common unaries §3, using the interval $[0,1]$. Uniformity in (2) is not asserted over arbitrarily complex choices of $G$ as a separate field.

## 2. Countable labels and the common symbol

Fix countable lists of bounded real unary and singleton functions needed to generate $G$ in $L^2$, by choosing a sequence of finite linear combinations from (1). We may take the functions in $[-1,1]$. Let $R,C_0,S,Y$ denote the corresponding row, column, symbol and private labels, each taking values in a countable product of compact intervals. We will enlarge the first, second and fourth lists below. Joint laws of countably many labels in the limit are ordinary probability laws, obtained by taking limits of continuous cylinder moments (or passing to a jointly converging subsequence). The function $G$ is represented by a measurable $g(R,C_0,S,Y)$ in $[0,1]$ on the resulting cell law. The same representation holds at every slot by equality of the marginals, and integrals of their products are determined by these laws by bounded approximation.

Here is the precise symbol information to include. For a countable dense list of continuous cylinder tests of $S$, extend the corresponding functions of a single word by zero outside the product of nonzero spaces. Include in a countable frequency list all sequences of characters at the first $m$ largest Fourier coefficients of each such function for all fixed $m$, breaking ties arbitrarily. Write $\pi(z)$ for the label of all these signs on any binary word $z$, with addition on labels corresponding to multiplication of signs. Include $\pi(r),\pi(c)$ in $R,C_0$, and $\pi(j)$ in $Y$ for the word $j$ equal to $t$ on $J$ and zero elsewhere. We may include $\pi(s)$ in $S$. We have
$$
                         \pi(s)=\pi(r)+\pi(c)+\pi(j).              \tag{3}
$$
The individual row, column and symbol words are uniform on the punctured product. These three copies have a common law for $\pi$. All label spaces are standard Borel. Let $\sigma_\ell$ be the conditional law of $S$ given $\pi(s)=\ell$ under its single-word law. Choose a measurable sampler $\mathcal S(\ell,U)$ from this kernel for independent uniform $U$ on $[0,1]$.

We justify two uses of the same symbol kernel.

* In one cell, conditional on $R,C_0,Y$, the law of $S$ is $\sigma_\ell$ with $\ell$ given by (3).
* In a matched rectangle, given the **two outer** labels $(R,C_0,F)$ and the two **middle** private labels, the common middle symbol has law $\sigma_\ell$, with $\ell$ computed by (3) at either middle. The statement also holds with the outer private labels included.

To verify these assertions it suffices to test a symbol function orthogonal to the $\pi$ label against finite products of the conditioning variables. Here are details about the Fourier cutoff implicit in this assertion. For a fixed continuous cylinder function $D$ of the original symbol list, project $D$ in the single-word law on the first $m$ frequency bits and write the residual $D_m$. These finite projections can be taken on the actual finite marginals before passage to the limit. The functions have a fixed sup bound and converge in limiting $L^2$ to the corresponding conditional expectations as $m$ grows. Then
$$
     \lim_{m\to\infty}\limsup
       \max_\xi|\mathbb E_{s\in P}D_m(s)\chi_\xi(s)|=0,           \tag{4}
$$
where the inner limit is taken in the chosen limiting convention and $P$ denotes the nonzero product. Indeed, any sequence of characters with positive limiting absolute correlation with $D$ occurs among a fixed finite number of the largest coefficients of the zero extension by Parseval and the density lower bound for $P$. Along the ultrafilter it equals one of those sequences. Any sequence with positive limiting absolute correlation with a bounded function of finitely many listed bits equals a product of finitely many of the bits in the limit. For the latter observation use the finite Walsh expansion and the fact that the absolute mean on $P$ of any nontrivial character is at most $1/b_*$. Thus for fixed $m$ a maximizing sequence with nonzero limiting correlation with $D_m$ is measurable on the countable frequency label. Its correlation with $D_m$ is bounded by the limiting norm of the difference of the full and finite conditional expectations. This proves (4). It suffices to start with the listed countable dense family, since arbitrary test errors are bounded in $L^1$ by the symbol marginal.

In one cell condition on $J,t$. On its complement the law is the full additive triple $(r,c,r+c)$ conditioned on the three words being nonzero coordinatewise. The product conditioning probability is bounded below. Extend each word test by zero and apply the maximum Fourier coefficient estimate to the residual symbol test on the slice. Its mean Fourier maximum goes to zero by (4) and the two-direction random restriction lemma in [box slices §3](box-slices.md). Indeed the zero-extended residual has full Fourier maximum at most its maximum in (4), its $U^2$ fourth power is bounded by a fixed constant times the square of that maximum, and the mask is diffuse. The fixed letters on it may be sampled uniformly in the full spaces up to $o(1)$ total variation since its mean size is bounded. Take the size limit first and then $m$ large.

For the second assertion use the same argument on the ordinary sites of the matched law after conditioning on the exceptional types and all their letters. Common sites have probability $o(1)$ and may be dropped. On the ordinary part take full independent $x,u,p$, with $y=x+p,v=u+p$ and middle symbol $x+u+p$. Condition on all the required nonzero restrictions, at bounded cost. Put these restrictions in the two outer fields, including the requirement $p\ne0$ at every ordinary site, and in the symbol test ($x+u+p$ nonzero at every such site). At fixed $p$ the product of the two outer fields separates in $x,u$, so the maximum Fourier coefficient of the restricted residual controls the integral. The frozen symbol on the special coordinates has uniform nonzero marginal given the masks, including at type $A$ where it is a sum of distinct letters. The union of the three sets is diffuse. For the original law this follows either from the independent-mask approximation or directly from the site probabilities. The same random restriction estimate proves the second assertion, without conditioning the Fourier error on the values of the other tests. This procedure gives exactly the announced kernels by testing finite symbol projections and passing to their limits.

## 3. Two conditionally independent sides

For the outer $A$ and the middle $B'$ take the side label
$$
                W_1=(R(x),C_0(y),F(A),Y(B')),
$$
and for $D,C'$ take $W_2=(R(u),C_0(v),F(D),Y(C'))$. In the limit these are identically and independently distributed **conditional on a common random parameter** $Z$. In addition the row label on either side is independent of $Z$. In a single side $R,C_0,Y$ have the product of their marginal laws, and $Y$ is independent of $(R,C_0,F)$.

We prove the assertions by a finite sampling comparison. They refer only to the indicated labels. We are not claiming conditional independence of all the original cells or of their actual letters.

Ignore all-common sites. Condition on the common outer mask $I$. Draw the two further masks $J,K$ independently with their correct individual conditional laws off $I$. In the one-diagonal case their collision probability is $1/(L-1)$. In the original law the cost of this replacement is $O(\sum b_i^{-2})$ uniformly in $I$, by the exclusive-site calculation in [outer squares §2](outer-squares.md). Take $z$ uniform nonzero off $I$ and zero on $I$. Each side uses the following independent experiment given $I,z$.

* On the first side draw $J$ as above. Draw $j$ supported on $J$, independently uniform nonzero there excluding $z_i$ at each site. Give this side the private label $Y(J,j)$. Put $p=z+j$.
* Draw the outer letters on $I$ uniformly, and off $I$ draw $x$ independently at the sites, each nonzero except $p_i$. Set $y=x+p$ everywhere. Evaluate $R(x),C_0(y),F(A)$.
* The other side uses $K,k,p'=z+k,u,v$ with exactly the same rule.

For disjoint masks the joint law of $p,p',j,k$ is precisely that of outer squares §2. In particular $z=p+j=p'+k$. The replacement of the actual outer rows by the independent draws just described costs $o(1)$ on products of bounded side tests. To see it, first separate the two outer letters on $I$ and the ordinary rows as in outer squares §3. Next replace the forced rows on $J\cup K$ by their ordinary marginals using the same support estimate at fixed $p$ or $p'$. For this estimate first take side tests of the form $h(R,C_0,F)d(Y)$ and drop the two $d$ factors in the absolute error. General products of continuous side tests follow by bounded approximation with finite sums of such products. Keeping $d(Y)$ in the row projection itself would not be justified. This proves convergence of the indicated moments to those of the independent-side experiment.

The law of the pair of side labels is therefore a mixture of identical product laws. More precisely, the random conditional probability measure of one side given $I,z$ has a limiting distribution on the space of probability measures on the compact label space. Take that random measure as $Z$, then draw the two sides from it independently. This gives exactly the desired joint label law.

To see that the row law of $Z$ is constant, for each fixed $I,J$ the word $p$ off $I$ is uniform nonzero. Conditional on $p$, the row has the unequal transition on the off-mask sites, and fresh letters on $I$. Its centered conditional expectation norm from a row test to a function of $p$ is at most $1/(b_*-1)$ by tensorization. Averaging the resulting function of $p$ given $I,z$ is a further contraction by Jensen. The reference mean is the same for every $I,J$. A countable dense family of continuous row tests now proves independence of $R$ and $Z$ in the mixture.

In a single side, given $I,J$ the joint law of $p$ and $j$ differs from the product of the two marginals by at most $\sum_{i\in J}1/b_i$, negligible on average. Also $J$ itself is asymptotically independent of $I$ in total variation, since their joint law under the original sampling differs from independent masks by $o(1)$ and the replacements above cost $o(1)$. Thus $Y$ is independent of the outer label in the limit. Finally $R,C_0$ are independent in a single cell in the limit. In fact for the original law the two words are independent before conditioning. In both regimes even the triple of row, column and **own** private data has product limiting law. Given the own mask and letters, first replace the unequal coupling off the mask by independence at cost at most $1/(b_*-1)$ on separated tests. The two conditional unary means are close to their unconditioned means in mean square by orthogonal tensor supports, since the maximum probability for a fixed position to belong to the own mask is $o(1)$. This also proves the corresponding independence for the actual cell in §2.


## 4. Matching only the row labels

Define, with the appropriate frequency coordinates of the labels,
$$
  H(r,c,y,U)=g\big(r,c,\mathcal S(\pi(r)+\pi(c)+\pi(j_y),U),y\big).
$$
Here $y$ denotes a private label, $j_y$ its defect in the frequency label, and the notation $\pi(r),\pi(c)$ selects the labelled coordinates. Use one uniform random seed $U$ independent of both sides and $Z$. Write $W_i=(R_i,C_i,F_i,Y_i)$. By (3) and the two uses of the same symbol kernel, the quantity in (2) is exactly
$$
      \mathbb E F_1 F_2 H(R_2,C_1,Y_1,U) H(R_1,C_2,Y_2,U).         \tag{5}
$$
Indeed the two computed frequency labels of the middle symbol agree almost surely, by the actual matching relation. A single seed is essential here. The kernel need only be defined arbitrarily outside its almost-sure domain.

Let $\mathcal P_m$ be increasing finite partitions generating the row label, and let $\mu$ be the row marginal. Change the law by the density
$$
     D_m=\sum_{\substack{B\in\mathcal P_m\\\mu(B)>0}}
                  \frac{1_{R_1\in B}1_{R_2\in B}}{\mu(B)} .
$$
Each such density is bounded and has conditional mean one given $Z$, since the row marginal does not depend on $Z$. In the new law the sides are conditionally independent and identically distributed given $Z$ and the selected bin, with that bin drawn from $\mu$. Moreover the first side's law is unchanged and the second row, given the entire first side, is a fresh draw from $\mu$ inside its bin. The symmetric statement holds as well.

Under this changed law,
$$
        \mathbb E_{D_m}|H(R_2,C_1,Y_1,U)-H(R_1,C_1,Y_1,U)|^2
                         \longrightarrow0.                       \tag{6}
$$
Indeed $R_1$ is independent of $(C_1,Y_1,U)$ in the single-side marginal. Given these variables and the bin, the two rows are independent draws from the same restricted marginal. Thus the left side is twice the mean conditional variance of $H$ given the bin and these variables, tending to zero by $L^2$ convergence of conditional expectations. The analogous estimate holds on the other side. There is no assumption of pointwise continuity of $g$ or of the symbol kernel.

If (5) were zero, its nonnegative integrand would still have zero expectation under each changed law. But after the replacements (6), the latter expectations are at least
$$
                  \big(\mathbb E F_1 H(R_1,C_1,Y_1,U)\big)^2-o(1)
$$
by conditional independence given $Z$, bin and seed, and Jensen. To bound the mean inside the square, write $f_0(r,c)=\mathbb E(F\mid R=r,C_0=c)$ under the true cell marginal and $h_0(r,c)=\mathbb E(G\mid R=r,C_0=c)$. By §3 the private label on the first side is independent of the outer cell, and under the single-cell law its own private label has the same marginal independently of the two unary labels. By the single-cell symbol kernel the mean in question is $\mathbb E f_0 h_0$. This is at least $(\mathbb E FG)^2$, since $\mathbb E(FG\mid R,C_0)\le\sqrt{f_0 h_0}$ by conditional Cauchy and the $[0,1]$ bounds. It is positive. For the projection choice it is also $\mathbb E f_0^2\ge(\mathbb E F)^2$ by the tower property. This contradiction proves (2). The tilted expectations give positivity, not a fourth-power bound under the original law, since the densities $D_m$ need not be uniformly bounded in $m$.

## 5. What a counterexample must use

The conclusion implies a uniform positive lower bound in the regimes of §1 at each fixed positive density for marks belonging in the limit to $\mathcal U$. In particular this covers a fixed Boolean rule applied to arbitrary bounded finite palettes of row, column, symbol and full diagonal data. If a sequence of positive-density marks had vanishing four-hit probability, telescoping the two middle fields between $G$ and $F$ would give a nonzero limiting integral with $F-G$ in a middle slot and bounded partner fields. These statements are independent of any box inverse theorem.

Now also invoke [middle updates (3),(4)](middle-updates.md). A surviving witness for the centered field $F-G$ must use a form of **unbounded global alternating rank**, since at bounded rank the zeroed sign splits into bounded sums of (1). For the symmetric component the private adjustment to the three unary phases uses $r+c+s=j$ as in zeroed middles §4, and the bounded-rank remainder splits by characters. The chosen witness may nevertheless be confined in the update average to masks with **bounded alternating rank on the active sites**. This last assertion is about the support used for the pairing, not about every site of the ambient product. It is a joint restriction on any remaining obstruction. It does not exclude forms with only cross-coordinate entries, or many small diagonal blocks.

