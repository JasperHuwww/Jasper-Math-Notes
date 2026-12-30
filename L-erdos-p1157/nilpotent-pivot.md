# A single matching direction over an arbitrary bounded-class nilpotent quotient

[PROOF mod LIT, provisional hand proof for priority review] This is a relative version of [group crossing](ramsey/group-crossing.md). It uses the topological word recurrence input in [nilpotent palettes §2](ramsey/nilpotent-palettes.md). No measure recurrence theorem is used. The order of the invariant means in §§5–6 matters.

## 1. Statement

Let $G=G_n$ be finite groups of order tending to infinity with arbitrary normal subgroups $K=K_n$. Suppose that $Q=G/K$ is nilpotent of class at most a fixed $c$, and
$$
     \min_{\substack{\pi\in\widehat K,\ \pi\ne{\bf1}\\ d_\pi\le7}}
                 |G\cdot\pi|\ \longrightarrow\infty             \tag{1}
$$
for the conjugation action on complex irreducible classes. The empty minimum is infinity. Then in **one prescribed orientation** every two-colouring has $\Omega(|G|^3)$ monochromatic matched four-sets, and every mark of density at least $1/2-\epsilon$ has $\Omega(|G|^3)$ matched four-sets for some $\epsilon>0$. They span at most seven points. The conclusion also holds on bounded-index overgroups by restricting to pairs of left cosets, for the density case using a densest pair.

For example this allows every normal $K$ with no nontrivial representation of degree below eight. There is no splitting condition, no bound on the exponent of $Q$, no uniform FAb assumption and no density recurrence assumption on $Q$. Even a large abelian $K$ is allowed when all nontrivial character orbits grow. This proof does not give the result for all extensions with nilpotent quotient.

For the proof use $L(x,y)=xy^{-1}$ and the square with rows $x,xg$ and columns $y,yg$. The equal labels are on its main diagonal. All pivots admit this convention after relabellings. It suffices to rule out signs $f:G^2\to\{\pm1\}$ with monochromatic probability $p=o(1)$ for independent uniform $x,y,g$, by [local flips §5](local-flips.md). Repetitions cost $1/|G|$ and the multiplicity on distinct sets is bounded. An alternating square has the same signs at each matched pair and the opposite sign at both other cells. Its probability is at most $p$, since the sum of the four adjacent sign products averages to a sum of squared line means and is four times the monochromatic indicator minus four times the alternating indicator.

## 2. A bound for a single step coset

Use right $K$ coordinates on each coset of $K$. Write $\mathrm{av}$ for the average over the two independent starts in two specified cosets. Consider one fixed step coset $q\in Q$ with representative $g$, and the conditional operator
$$
          D_q H(x,y)=\mathbb E_{k\in K} H(xgk,yk^{-1}g^{-1}).
$$
It maps functions on the target pair of cosets to functions on the source pair, preserves constants and means, and has norm at most one. On the source use coordinates $x=x_0 a,\ y=y_0 b$. Take target origins $x_0g,y_0g^{-1}$. With $\alpha(a)=g^{-1}ag$ the target coordinates are
$$
                    (\alpha(a)k,\ \alpha^{-1}(bk^{-1})).
$$
Thus after a unitary change on the input the operator averages $(a,b)\mapsto(ah,b\alpha(h)^{-1})$ over $h=\alpha^{-1}(k)$. By Schur orthogonality the output lies on the right types $(\pi,\rho)$ with $\pi\simeq\rho\circ\alpha$, and the block norm there is $1/d_\pi$. Indeed on the two right indices the average is interchange divided by the common dimension, after identifying equivalent representations. Fibre origins only change left indices.

For any real source and target fields $H,H'$ bounded by one, write $H^\circ,H'^\circ$ for their separately centred versions on these coset pairs. If $P_q$ projects onto the compatible nontrivial type pairs through degree seven on the source, then
$$
  |\mathrm{av}\ H^\circ D_q H'^\circ|
       \le \tfrac18 \|H^\circ\|_2\|H'^\circ\|_2 + \|P_q H\|_2 .   \tag{2}
$$
For $q$ uniform **independent of the source field and source cosets**, the mean of $\|P_q H\|_2^2$ is at most the reciprocal of (1). For each source pair of types the probability of compatibility is at most this reciprocal by the orbit formula. There is no independence condition on the target. An arbitrary auxiliary variable can be frozen or averaged if the stated source independence holds before its removal.

## 3. Monochromatic fibre biases on a fixed list of words

Take $W$ and $m$ as in [nilpotent mean §1](nilpotent-mean.md). Let $X,Y\in Q$ and $\phi:W\to Q$ be sampled by two uniform starts and independent uniform generator images. A word cell $(a,b)$ refers to the pair of cosets $(X\phi(a),Y\phi(b))$. Give $Q^2$ the two colours according to the sign of the mean of $f$ on the corresponding pair of cosets, including zero with the positive sign.

For any fixed finite list of word cells there is probability bounded below, independently of $n$, that all have the same colour. This is precisely [nilpotent palettes §2](ramsey/nilpotent-palettes.md) from [Bergelson–Leibman, Theorem 0.22, p. 5](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5). For clarity, use the theorem on the infinite nilpotent group $W^2$ with two copies of the letters and the same index order. Take the increments on the two sides from the same list of free generators in their respective factors. There is a fixed finite length and a nonempty common subset of indices, with some left translator. A finite list of possible translators suffices by compactness of the space of two-colourings, since every success is a cylinder condition. Evaluate the free generators at independent uniform elements of $Q$ and add independent uniform left translations on the two sides. For each fixed translator and nonempty index subset the substituted increments for the different letters are independent uniform, and the final starts are independent uniform even conditional on all increments. The union bound proves the assertion.

On any fixed finite list we can simultaneously require the following errors to tend to zero in the selected experiments.

* For any fixed word starts $(a,b)$ and any step word $t$ fresh for the empty list, the conditional monochromatic and alternating probabilities vanish. These probabilities sample independent uniform lifts of the two start cosets and of $\phi(t)$. Before selection their means vanish since the two fresh uniform starts absorb any dependence on the words, and $\phi(t)$ is uniform.
* The error $\|P_{\phi(t)}H\|_2$ in (2) vanishes for $H=f$ on any such start pair. We will also use
$$
   R(x,y;I,J)=f(x,y)f(xI,y)f(x,yJ)f(xI,yJ),\qquad
   R_\pm=(R(x,y;I,J)\pm R(x,y;J,I))/2.                           \tag{3}
$$
For fixed words $i,j$, let $I,J$ be independent uniform lifts of $\phi(i),\phi(j)$. Require the same error to vanish in mean over $I,J$ for both $R_\pm$ when $t$ is fresh for $i,j$. Before selection the start cosets are independent of all the generator images. Also $\phi(t)$ is independent of the two direction readings. Thus (2) gives the required vanishing, for each fixed test.

These selections follow by Markov and the fixed positive probability for the finite list. Exhaust all countably many tests by increasing finite lists and take a diagonal subsequence. We henceforth have deterministic $X,Y,\phi$ at each stage. All fixed word cells eventually have biases of one common weak sign, and the two error assertions hold for every specified fixed test. No uniformity over growing word lists has been assumed.

## 4. A stationary experiment and the upper bound on even parity

Use the following expectation convention. At word starts $(a,b)$ take independent uniform $x,y$ in the two corresponding cosets. A direction word $i$ has a uniform lift $I$ in the coset $\phi(i)$, independent of the starts. Distinct formal variables use independent lifts even for equal word values. A product written with the same capital letters uses their actual product. For fixed words first take the finite expectations, then a simultaneous subsequential limit of all the scalar expressions used below, and finally average the start words by $m_a m_b$. Denote this operation by $\mathcal E$. All the inner limits exist after selection since only countably many finite moments and correlations are needed. This is a positive normalized linear functional. Every application of Cauchy or a Gram inequality below concerns a finite family before completion.

Right shifting $x,y$ by lifts of any two fixed words leaves the start law stationary in this convention. Indeed for each value of the lifts the new starts are again independent uniform in the indicated cosets. The two deterministic word shifts are absorbed on the right by $m_a,m_b$. This remains valid with the lifts retained as auxiliary variables, even when the two shifts are dependent. In particular at the common label, shifting the distinguished vertex from $1$ to $i$ replaces vertex readings $1,i,j$ by $i^{-1},1,i^{-1}j$. The actual lifts $I^{-1},I^{-1}J$ are again independent uniform on their respective cosets by a bijection. We will also use stationarity for products of coset averages with the same auxiliary $I,J$.

Write
$$
     A(P,Q')=f(xP,yP)f(xQ',yQ')f(xP,yQ')f(xQ',yP),\qquad
     B(P,Q')=(1+A(P,Q'))/2 .
$$
Here $P,Q'$ are actual directions, and $1$ denotes the identity element itself. Set $e=m_i\mathcal E B(1,I)$. For mean-almost every $i$ the step is fresh, so both monochromatic and alternating probabilities vanish by §3. Since on a two-against-two square of nonalternating type both diagonals have opposite signs, we have
$$
     2e=-m_i\mathcal E\, f(x,y)f(xI,yI)
         -m_i\mathcal E\, f(xI,y)f(x,yI).                         \tag{4}
$$
In this note mean-almost every means that the assertion holds on a specified set of mean one. Only finite intersections of such sets will be used at any one averaging step.

The first correlation on the right before its minus sign is nonnegative. At every vertex $j$ including $1$, take $a_j(x,y)$ to be the average of $f(xJ,yJ)$ over a uniform lift of $j$, including a uniform element of $K$ at the identity word. Then $\mathcal E a_j a_l$ is a stationary Gram kernel by the simultaneous start shift above. For $j=1$ the first lift can be absorbed into the starts and its inverse into the second lift, so the kernel at $(1,i)$ equals the integrand in the first correlation. Apply [nilpotent mean (3)](nilpotent-mean.md).

For the second correlation replace $y$ by $yI$ in the start pair. Thus we average $f(x,y)f(xI,yI^{-1})$. The constant part of (2) is a product of two biases of the same weak sign. Its centred part is bounded below by $-1/8$ after the error of §3. Hence
$$
                                e\le1/16.                        \tag{5}
$$

## 5. The upper crossing estimate

All means of directions in the next display are taken from the inside out, first $t$, then $j$, then $i$. They lie **outside** $\mathcal E$. Define
$$
 \begin{split}
 C_4&=m_i m_j m_t\mathcal E\, R(x,y;I,J)R(xT,yT^{-1};J,I),\\
 C_3&=m_i m_j\mathcal E\, R(x,y;I,J)R(x,y;J,I).
 \end{split}
$$
We claim
$$
                  C_4\le \tfrac12+\tfrac12(1+C_3)/2 .             \tag{6}
$$
Use $R_\pm$ in (3). For fixed $i,j$ and after $m_t$, the bilinear pairing under this inverse translation is symmetric. Change starts to $(xT,yT^{-1})$ and invert $T$, using inversion symmetry of $m_t$. Hence the mixed terms cancel **before** the averages in $i,j$. There is no need to exchange $i$ and $j$.

The $R_+$ contribution is at most $\mathcal E R_+^2$ by Cauchy and stationarity. To bound the subtracted $R_-$ contribution below, put $H=R_-$ and write $\bar H$ for its mean in both start fibres at the current word cell, with $I,J$ retained. At each fixed $t$ fresh for $i,j$, (2) and the arithmetic-geometric mean inequality give
$$
 \mathcal E\, H(x,y)H(xT,yT^{-1})
 \ \ge\ \mathcal E\,\bar H(a,b)\bar H(at,bt^{-1})
                    -\tfrac18\,\mathcal E (H-\bar H)^2 .
$$
We suppress $I,J$ here. The averaged target variance equals the source variance by stationarity. After $m_t$ the first term is at least $-\tfrac12\mathcal E\bar H^2$ by [nilpotent mean (1)](nilpotent-mean.md). Indeed the translates $\bar H(ah,bk)$ have a stationary Gram matrix indexed by $(h,k)\in W^2$. The Hilbert completion of their formal span carries the two commuting translation actions. The spectral estimate applies to the vector indexed by $(1,1)$. Thus the whole subtracted term is at least $-\tfrac12\mathcal E R_-^2$. Now $R_+^2+R_-^2=1$ and $R_+^2=(1+R(x,y;I,J)R(x,y;J,I))/2$, proving (6).

## 6. Lower crossing and the triangle test

By the algebra of [odd group words (3)](odd-group-words.md), shifting the second start to $yT^{-1}$ in the first expression, we obtain
$$
 \begin{split}
 C_4&=m_i m_j m_t\mathcal E\,
                  A(1,T)A(I,T)A(1,TJ)A(I,TJ),\\
 C_3&=m_i m_j\mathcal E\, A(1,I)A(1,J)A(I,J).
 \end{split}                                                     \tag{7}
$$
We prove $C_4\ge(1-2e)^4$ **in this order of means**. At a fixed $i$, form
$$
             b_h=\mathbb E_{P:\, th} A(1,P)A(I,P)
$$
as a function of $t$, the starts and $I$. Here the expectation in $P$ uses a uniform lift of $th$. Give the functions $b_h$ the inner product obtained by $m_t\mathcal E$. The Gram matrix is stationary in $h$ by right invariance in $t$. Conditional on $I$ and the starts, $T,TJ$ are independent lifts of $t,tj$. Consequently (3) of nilpotent mean applied with outer variable $j$ bounds $C_4$ below by
$$
   m_i \big(m_t\mathcal E\,A(1,T)A(I,T)\big)^2
            \ \ge\ \big(m_i m_t\mathcal E\,A(1,T)A(I,T)\big)^2.
$$
Shift the common base by $T$. Then $T^{-1},T^{-1}I$ are independent lifts over $t^{-1},t^{-1}i$, so the inner expression prior to squaring becomes
$$
             m_i m_t\mathcal E\, A(1,T) A(1,TI)
$$
by inversion symmetry. The same stationary Gram argument, now with fields $\mathbb E_{P:\,th}A(1,P)$ and outer variable $i$, bounds this below by $(m_t\mathcal E A(1,T))^2=(2e-1)^2$. This proves the claimed fourth power.

Finally in the triangle in (7) each positive edge must have unlike endpoint colours, up to mean zero error. For $(1,I)$ and $(1,J)$ use §3. For $(I,J)$ shift by $I$ and take $j$ fresh for $i$. The triangle with all three positive edges therefore has mean zero. Each edge has mean positive probability $e$, and the mean of the product of each two incident positive indicators is at least $e^2$. For the wedge at $1$ this is (4) of nilpotent mean on the vectors $\mathbb E_{I:\,i}B(1,I)$ with inner product $\mathcal E$, followed by Cauchy. At $I$ shift by $I$ and use left invariance in $j$, then inversion in $i$. At $J$ shift by $J$ and invert the inner $j$, giving $m_i m_j\mathcal E B(1,J)B(1,JI)$. Apply the same stationary argument as in the previous paragraph with $B$ in place of $A$.

Counting odd numbers of positive edges gives
$$
                      (1+C_3)/2\le3e-6e^2.
$$
Combine this with (5), (6) and the fourth power. At $1/16$ the lower bound is $2401/4096$ and the upper bound $2384/4096$. The discrepancy only grows for smaller $e$. This contradiction proves §1.

## 7. Finite checks and scope

[DATA] [Integer checks](code/check_codex_nilpotent_pivot.py) verified the central multiplier and its two conjugations on Heisenberg groups over four prime fields (3123 power samples). They tested 6052 coset formulas and 52 lift bijections on symmetric and dihedral groups, 25000 crossing identities and 389376 ordered samples in the comparison between the two moment readings. They do not test an infinite mean, the word selection or (1) on an asymptotic family.

The proof really uses the orbital hypothesis only on source fields. For $R_-$ it suffices to remove the nontrivial one-dimensional types, as a bound $1/2$ suffices for the centred part in §5. For $f$ it is enough to remove the specified low types in its projected squared mass. The full condition (1) makes both assertions automatic. The proof never needs a monochromatic conclusion for an arbitrary positive-density submark of $Q^2$.

## 8. Testing the hypothesis on the ambient group

Suppose now that $K$ is the nilpotent residual of $G$, the final term of its lower central series, and $G/K$ has class bounded by $c$. In particular $K=[K,G]$. The following suffices for (1):
$$
  \text{for every fixed }d,\quad
  \text{eventually every degree-}\le d\text{ representation of }G
  \text{ kills }K .                                               \tag{8}
$$
This formulation allows arbitrarily many representations at each degree. It only compares their images with a specified quotient.

In fact for a nilpotent residual, (8) is equivalent to divergence of the minimum orbit size at **each** fixed degree cutoff on $K$, allowing the empty minimum. One direction is restriction, since the nontrivial constituents of a representation of degree at most $d$ form an invariant list of length at most $d$. For the other, suppose a nontrivial irreducible $\pi$ on $K$ of bounded degree has bounded orbit. Its stabilizer $J$ contains $K$ with $[G:J]$ bounded. On $\operatorname{End}(V_\pi)$ let $J$ act by conjugation by intertwining operators for $\pi$. The scalar ambiguity cancels, giving a representation of degree $d_\pi^2$ whose restriction to $K$ is conjugation by $\pi$. Induction from $J$ gives an ambient representation of bounded degree. By (8) this forces $\pi(K)$ to be scalar, so $\pi$ is a character.

Let $H$ be the normal core of $J$. Then $K\le H$, $[G:H]$ is bounded, and $K\le H'$ since every character of $H$ induces a representation of bounded degree on $G$. The invariance of $\pi$ gives $[H,K]\le\ker\pi$. We claim $K=[H,K]$ here.

To prove this claim pass modulo $[H,K]$ and use the same letters for the images. Now $K$ is central in $H$, so $H$ has class at most $c+1$. The action of $G$ on $H/H'$ is nilpotent of length at most $c$, since $[H,{}_cG]\le K\le H'$ (left-nested commutators). For each $j\ge1$ the action on $\gamma_j H/\gamma_{j+1}H$ is nilpotent of length at most $jc$. Indeed this group is a quotient of $(H/H')^{\otimes j}$ by the equivariant multilinear iterated commutator map. Multilinearity modulo the next lower central term follows from the two product identities for commutators and $[\gamma_i H,\gamma_l H]\le\gamma_{i+l}H$. Filter the tensor product by the total level in the $j$ copies of the descending filtration given by repeated differences $g-1$. A simultaneous difference raises that level by at least one, by telescoping. Thus sufficiently many commutations with $G$ kill all of $H$, by descending its finite lower central series. But $K=[K,G]$ persists in this quotient, so $K=1$ there. This proves the claim and contradicts nontriviality of $\pi$.

An elementary test for the character part alone is therefore $K\le H'$ eventually for all bounded-index $H$ containing $K$. Conversely if this fails, a character of $H$ nontrivial on $K$ restricts to a nontrivial $K$ character fixed by $H$. With (8), the proof above uses only the indices arising from a putative bounded orbit and their normal cores. One should keep $K=[K,G]$ for this argument. Central subgroups of large extraspecial groups need not satisfy the conclusion about orbits merely because all ambient small representations kill them.
