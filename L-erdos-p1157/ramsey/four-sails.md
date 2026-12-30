# Four colours force cubic sail count with bounded private alphabets

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. Statement

Use the binary projective bases, selected Latin tables and external sum rule of [slot palettes §1](slot-palettes.md). Allow arbitrary finite abelian slot groups $G$ varying with the system. Each point has $q$ private states with $q$ bounded. On a base line, the colour can be any function of the selected profile, with access to all the private states there. In particular a private output can depend on all selected input slots.

**Four colours force $\Omega_q(M^3b^3)$ monochromatic sails.** The conclusion concerns the transversal blocks alone and survives completion. It improves [middle private §3](middle-private.md) at the equality case. The four-colour counterexample of [Steiner stars §13](steiner-stars.md) uses an unbounded private alphabet.

We give the argument in full because the private conditioning and the order of the Fano roles both matter.

## 2. Homogeneous Fano data

Assume a sequence with $o(M^3 b^3)$ monochromatic sails, passing to fixed $q$. Use labels $1,\ldots,q$ for the private states of each fibre. For a uniform block on one ordered base line write $P_i$ for the private state at role $i$ and $Y_i(j)$ for the slot of that point addressed by the point of role $j$. Order each line by its reduced row basis followed by the sum. Let $c$ range over four colours, including unused colours if necessary. Write
$$
     \mu_c(u,y,v)=q^2\Pr\{\text{colour }c,\ (P_1,P_2,P_3)=(u,y,v)\}.
$$
The sum over any one private argument is the conditional colour probability given the other two arguments. This uses pairwise uniformity, since any pair of actual inputs generates a uniform block. Given the two input private states, the four input slots are independent uniform on $G$.

For each ordered pair of distinct roles $i,j$ and private states $u,v$, put
$$
 S_{ij}^c(u,v)
   =\{z:\Pr(c\mid P_i=u,P_j=v,Y_i(j)=z)\ge\theta\}.
$$
Use the conditional probability of colour alone, with the third private output unrestricted. The cutoff $\theta$ tends to zero. Write $s_{ij}^c(u,v)$ for the normalized measure. For each fixed pair of private inputs, the conditional mass of successes outside either directed support is at most $2\theta$. In particular, if $p_{ij}^c(u,v)$ denotes the corresponding conditional colour probability, then
$$
      p_{ij}^c(u,v)\le s_{ij}^c(u,v)s_{ji}^c(v,u)+2\theta .        \tag{1}
$$

Record all the $\mu$ and $s$ values rounded to a vanishing mesh. For each support also record the sign of its closest half-size coset of an index-two subgroup. More precisely choose a nontrivial real character $\chi:G\to\{\pm1\}$ and sign $(-1)^e$ minimizing the measure of symmetric difference from $\{z:\chi(z)=(-1)^e\}$. Record the bit $e$ only, using a dummy bit if no such character exists. Break ties in any fixed manner. The list of records has bounded cardinality at each fixed stage, independently of $G$.

By finite vector Ramsey and averaging, a positive proportion of three-spaces have a common line record at that stage. Each ordered sail test chooses a transversal line $B$ and external point $h$ in the three-space, and samples a uniform block over $B$ and a separate uniform centre over $h$. Each test has $b^3$ inputs. The projected positions span the three-space and the actual four-set has bounded input multiplicity. Therefore the sum of the finitely many test probabilities on a uniform three-space tends to zero. Choose homogeneous spaces with all tests $o(\theta^3)$ by taking the system size sufficiently large at each stage. Pass to limits for all scalars and to constant recorded bits. Use the same notation for the limiting scalars below. They are common across all seven lines in role notation. Actual supports and actual characters are still allowed to vary.

## 3. The common-offset test

For a line $B$ and a colour and ordered private profile on it with $\mu_c>0$ in the limit, fix a selected profile of that colour and private pattern so that its external offset $\beta_B(h)$ at each $h\notin B$ passes the following tests. For every choice of the private centre value $w$, set $S_p$ equal to the support of the raw slot from the hit $p\in B$ towards $h$ in their spoke, with the private state prescribed at $p$ and state $w$ at $h$. Then
$$
              (1_{S_{p_1}}*1_{S_{p_2}}*1_{S_{p_3}})(\beta_B(h))
                             =o(1)                               \tag{2}
$$
for the three hits, with normalized convolution. The **same offset** works at every private centre value. Indeed the successful transversal event has probability bounded below and each private centre costs $1/q$. Given the selected profile and the private centre, the three slots at $h$ are uniform subject to their sum being $\beta_B(h)$. At these directed hits the remaining nine inputs on the three spokes are independent uniform. Six are centre slots at distinct addresses $p,p+h$. The other three are the individual hit entries at three distinct external addresses $p+h$ of the transversal. Thus when all hits are heavy, the probability of the three spoke colours is at least $\theta^3$. Averaging the nonnegative errors over the same transversal profile and summing over the bounded list of centres gives (2). The spoke outputs need no prescribed private values.

Whenever all three support densities in (2) are positive in the limit, **any two sum to at most one**. Otherwise at every value of the third letter there is a positive overlap of the two others under the required sum.

## 4. Propagating the half-size bound

Identify the Fano plane with the nonzero binary triples written as integers $1,\ldots,7$, using the least significant bit as first pivot. Its seven ordered lines are
$$
 (1,2,3),\ (1,4,5),\ (1,6,7),\ (2,4,6),\
 (3,4,7),\ (5,2,7),\ (5,6,3).
$$
This is also the ambient order in the reduced basis of the homogeneous space. Suppress $c$ in the support notation.

**Outside private values equal.** Suppose $\mu_c(u,y,u)>0$. Use $B=(3,4,7)$ and $h=1$ with centre state $u$. Its hits have support sizes $s_{31}(u,u),s_{21}(y,u),s_{31}(u,u)$, all positive. With $B=(1,2,3)$ and $h=7$, again with centre state $u$, the sizes are $s_{13}(u,u),s_{23}(y,u),s_{13}(u,u)$. Thus $s_{31}(u,u),s_{13}(u,u)\le1/2$. By (1), $p_{13}^c(u,u)\le1/4$. This bound also holds if all $\mu_c(u,y,u)$ vanish. Summing over the four colours forces equality for every colour and every $u$, and both directed sizes are $1/2$.

**Any outside pair.** Suppose $\mu_c(u,y,v)>0$. Use the same two tests with centre state $u$ at $h=1$ and $v$ at $h=7$. The sizes are now
$$
    (1/2,\ s_{21}(y,u),\ s_{31}(v,u)),\qquad
    (s_{13}(u,v),\ s_{23}(y,v),\ 1/2).
$$
They are positive by the chosen pattern and the previous paragraph. Thus the four unbounded entries displayed here are at most $1/2$. This gives $p_{13}^c(u,v)\le1/4$ on every pair. Summing again forces equality and both outside-to-outside support sizes equal $1/2$ for all private inputs and colours. We have also proved $s_{21}(y,u),s_{23}(y,v)\le1/2$ whenever the corresponding conditional colour probability is positive.

**Target in the middle.** Use $B=(1,6,7)$ with private pattern $(u,y,v)$ of positive mass, and $h=2$ with private state $y$. The spokes are $(1,2,3),(2,4,6),(5,2,7)$. The three sizes in (2) are
$$
                   s_{12}(u,y),\quad s_{31}(y,y),\quad s_{32}(v,y).
$$
The middle entry is exactly $1/2$ and the others are positive. Thus both are at most $1/2$. This works for every pair with positive conditional colour probability by choosing a positive completion in the remaining private position. Apply (1) and sum over colours one final time. For **every** pair of roles and private values,
$$
                        p_{ij}^c(u,v)=1/4,\qquad
                        s_{ij}^c(u,v)=1/2 .                      \tag{3}
$$
These are statements about the limits.

## 5. Two consequences of equality

First, given private inputs on each pair, the colour event differs from its rectangle of two directed supports by probability $o(1)$. Indeed by (1) the probability of successes outside the rectangle tends to zero, and both masses converge to $1/4$. Consequently on any line, conditional on $P_2=u$ and colour $c$, the law of $Y_2(1)$ has total variation distance $o(1)$ from uniform. To see it, generate using positions 2 and 3. Conditional on $P_2=u,P_3=v$ the rectangle event is independent of the slot $Y_2(1)$, and the colour has probability tending to $1/4$. Mix the conditional laws over $v$.

Second, for three sets of limiting measure $1/2$ satisfying (2), their three closest cosets have a **common nontrivial real character** for all sufficiently late terms, and each set differs from its coset by measure $o(1)$. Indeed use normalized Fourier coefficients. The contribution at the trivial character tends to $1/8$, so the absolute sum of the remaining products is at least $1/8-o(1)$. Parseval and Cauchy on the second and third factors give an upper bound $(1/4+o(1))\max_{\chi\ne1}|\widehat{1_{S_1}}(\chi)|$. The maximum is therefore $1/2-o(1)$. Any such character must be real because a distinct conjugate would make the nonconstant energy exceed $1/4+o(1)$. The sign of this coefficient gives the required coset with vanishing error. The same holds for each of the other sets. If two characters were different, the sum of products off the trivial character would be $o(1)$, by the vanishing residual $\ell^2$ norms, a contradiction. Alternatively the sum of the three coset variables would be uniform. Distinct signed character halves have symmetric difference at least $1/2$, so the minimizing sign bit in §2 is the correct one. If the three sign bits are $e_1,e_2,e_3$, their sum modulo two must be opposite to the bit of $\beta_B(h)$ under this common character. Otherwise the three cosets have normalized convolution $1/4$ there, with error $o(1)$ for the actual sets.

## 6. The unflipped transversal forces a constant sign

Fix one colour. Use $B=(2,4,6)$, $h=1$. All three hits are **role 2 in their spokes**, targeting role 1. Write $e(u,w)$ for the recorded sign of $S_{21}^c(u,w)$, common to all these spokes by homogeneity.

For a fixed centre private state $w$, the character of these supports is the same at all three hits and all source private values $u$, though it may depend on $w$. In fact any prescribed source value on any two hits extends to a positive limiting private triple on $B$ by (3). Apply (2) and §5 to that triple. This equates the two characters on these two spokes, for arbitrary arguments. Since the choices are finite, the assertion holds simultaneously for all sufficiently late terms. Denote the resulting character by $\chi_w$.

On the first hit, point 2 of the base, consider the conditional law given private source $u$ and colour $c$ on its spoke. In the mixture over the private centre $w$, the weights tend to $1/q$ by (3). By rectangle equality, the conditional law of $Y_2(1)$ for fixed $w$ differs by $o(1)$ in total variation from the uniform law on its signed character half. But §5 proves that the mixture is asymptotically uniform. In particular for each class of centre values with the same character the signs must balance at each $u$. This also follows by testing the mixture against that character.

Choose any $w_0$. Pass to a subsequence where $J=\{w:\chi_w=\chi_{w_0}\}$ is fixed. It is nonempty. For every private triple $(u_1,u_2,u_3)$ of positive limiting mass at $B$ and every $w\in J$, compare (2) at $w$ and $w_0$. The selected transversal and offset are the same in these two tests. Hence for $d_w(u)=e(u,w)+e(u,w_0)$ in $\mathbb F_2$,
$$
                     d_w(u_1)+d_w(u_2)+d_w(u_3)=0 .              \tag{4}
$$
By (3) take a triple $(u,u_*,u)$ of positive mass. Equation (4) forces $d_w(u_*)=0$ for every $w\in J$. Thus the signs of this entire nonempty character class agree at $u_*$, contradicting their balance. More explicitly, the test by $\chi_{w_0}$ has absolute mean $|J|/q+o(1)$ at that source, whereas the first assertion of §5 gives $o(1)$. This proves §1.

Neither the signs nor the private states are presumed independent in this last step. The two distinct inputs used are uniform pair marginals within the colour in the limit, and a single offset for all tested private centres. No assignment of private states simultaneously consistent with all base lines is needed.
