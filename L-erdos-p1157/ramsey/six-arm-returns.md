# Longer return words for the uncoloured host

[Provisional hand proof, independent review requested.] This removes the specific restriction $h=o(k)$ of [bundled arms (14)](bundled-arms.md) by changing the host statistic. It does not show that the fourth-trace criterion itself holds beyond that range. [Pinned returns](pinned-returns.md) combines the same 18-entry hypothesis with a second statistic to handle all three pivots jointly, including near-full palettes.

## 1. Deterministic transfer

Use a full Latin lift with exact balanced group names at a prescribed pivot, base order $m\to\infty$ and fibre size $h$, $n=mh$. Retain the matching convention $L_z(x,y)=1_{\{T(x,y)=z\}}$. For a fixed integer $r\ge2$ and a physical word $\mathbf z$ of length $2r$, write
$$
      N_+(\mathbf z)=\operatorname{tr}
        (L_{z_1}L_{z_2}^{\mathsf T}\cdots L_{z_{2r-1}}L_{z_{2r}}^{\mathsf T}),
   \quad
      N_-(\mathbf z)=\operatorname{tr}
        (L_{z_1}^{\mathsf T}L_{z_2}\cdots L_{z_{2r-1}}^{\mathsf T}L_{z_{2r}}).
$$
Define $I_r$ by requiring both traces on the **name table** to be nonzero. On the name table each trace is either zero or $m$. Indeed with name letters $\ell_i$, the forward pair of steps moves row $a$ to $\ell_2\ell_1^{-1}a$ and the backward pair moves column $b$ to $b\ell_1^{-1}\ell_2$. Thus the two closing equations are
$$
      (\ell_{2r}\ell_{2r-1}^{-1})\cdots(\ell_2\ell_1^{-1})=1,
      \qquad
      (\ell_1^{-1}\ell_2)\cdots(\ell_{2r-1}^{-1}\ell_{2r})=1 .
$$
For $r=2$ these are precisely the two name tests in bundled arms. The uniform law on $I_r$ is invariant under cyclic shift by one place, interchanging the two physical counts.

**Claim.** The conclusion of [bundled arms §6](bundled-arms.md), including (13) with the changes below, follows if
$$
 \mathbb E_{I_r}|N_+/m-1|=o(1),\qquad
 \mathbb E_{I_r}|N_+/m-1|(N_-/m)^2=o(1).                         \tag{1}
$$
In the second expression the whole product is averaged. By Hölder it suffices to have $\mathbb E_{I_r}|N_+/m-1|^3=o(1)$. The application is to every mark in such a host as soon as the base family has a uniform positive density square bound at that orientation.

### Proof of the operator step

Write $P_0$ for the name crossing matrix, with entries $1/m$ where $ij'=i'j$, zero otherwise. Put $K_r=\|P_0\|_{S_{2r}}^{2r}$. In particular $K_r\ge1$ by the constant vector. From the trace with one forward and one backward position,
$$
             K_r=m^2\Pr_{\mathbf z}[I_r],\qquad
             |I_r|=K_r m^{2r-2} h^{2r}.                         \tag{2}
$$
Here $\mathbf z$ in the probability is a list of independent uniform physical labels. Alternatively $K_r=\sum_\pi d_\pi^{4-2r}$ follows from the flip decomposition in [two-arm wedge §1](two-arm-wedge.md).

The bipartite name support is transitive on its edges. For example take a supported edge $(i,j)$ to $(i',j')$ with common label $\ell=ij'=i'j$. Apply the maps
$$
    (i,j)\mapsto(a i,b j c^{-1}),\qquad
    (i',j')\mapsto(a i' b^{-1}, j' c^{-1}).
$$
These preserve the constraint. They send $i,j,\ell$ to $a i,b j c^{-1},a\ell c^{-1}$ and these three parameters specify the entire edge. In particular $(P_0P_0^{\mathsf T})^{r-1}P_0$ is constant on the support. Pairing it with $P_0$ gives the value $K_r/m^2$ there.

In the notation of bundled arms §3 the operator $P$ consists of $m^{t-1}$ such components with uniform fibre averaging. Hence $\|P\|_{S_{2r}}^{2r}=m^{t-1}K_r$ and $(PP^{\mathsf T})^{r-1}P$ takes the value $m^{t-1}K_r/n^{t+1}$ on the support. The same pairing with diagonal test contractions, now by the $2r$-factor Schatten Hölder inequality, bounds the discrepancy in (3) there by
$$
                  \|A\|_{S_{2r}}/(m^{t-1}K_r)^{1/(2r)}.
$$
Expanding the trace of $(A A^{\mathsf T})^r$ gives a root contribution $N_+-m$ on the forward support and zero outside it. Each sparse auxiliary trace is dominated by $N_-$ at its group of physical labels and each dense one by $m$, with both zero outside the backward support. The $m^{t+1}$ from the $t+1$ traces times the probability in (2) is exactly $m^{t-1}K_r$. Thus the first moment in (1) controls the $2r$-th power of every dense-only discrepancy and the second expression controls the same power for the square of a sparse test. Cyclic shift ensures the transposed version. No other estimates in bundled arms §§4–6 require changing, except replacing $e_2^{1/4}$ in (12)–(13) by the $1/(2r)$ power of the second expression in (1).

## 2. A local law at arbitrary relative growth

Suppose now that both $m,h\to\infty$ and take $r=3$. The full Latin lift is random. Assume that for each $s\le18$ and each feasible prescribed set of $s$ distinct triples respecting the names,
$$
           \Pr[\text{all prescribed entries occur}]
                          \le(1+\eta)h^{-s},\qquad \eta=o(1),      \tag{3}
$$
uniformly. Feasibility here can simply mean no conflicting pairs within any block. No independence of blocks is assumed.

**Claim.** With probability tending to one the result of §1 applies to every positive-density mark, at each orientation with the stated base recurrence. More precisely
$$
       \mathbb E_T\mathbb E_{I_3}|N_+/m-1|^3
                                 \le O(\eta+1/m).                 \tag{4}
$$
In particular for a growing abelian base this gives cubic counts at each pivot in every fixed positive-density mark. The conclusion for a fixed minimum density is simultaneous over all such marks after the table is drawn. Neither a logarithmic growth relation nor a bound on the number of colours in terms of the block orders is used.

### First and third moments

For each deterministic full table and fixed legal name word the physical word average of $N_+$ is $m$. Indeed from each starting physical row the first five physical labels dictate the path. On closing names the last physical label has exactly one successful value among $h$. Thus the average number of returns is $n/h$.

For the third moment expand $N_+^3$ into three labelled walks of six steps with the same word. Compare to a model which for every base cell and every physical output of the correct name chooses an independent uniform bijection of the corresponding row and column fibres. This need not be a Latin lift. For a prescribed walk assignment the event asks for at most 18 distinct triples. Inconsistent requirements give zero in the true model. Otherwise the independent bijection model gives probability $\prod_{B,z}(h)_{s_{B,z}}^{-1}\ge h^{-s}$ where $s_{B,z}$ counts distinct triples at cell $B$ and label $z$ and $\sum s_{B,z}=s$. This is a termwise upper comparison with multiplier $1+\eta$ by (3). The comparison by positive walk expansion follows the method of [uniform transports §1](../uniform-transports.md).

If one physical label occurs just once, condition on all the other bijections in the comparison. As the starting **name** varies, the name positions before that step run through distinct names, since each step on names is bijective. Therefore that label uses $m$ different independent bijections in the $m$ walks of fibres. After composition with the other steps the return permutations on the $m$ starting fibres are independent uniform, whether the singleton is used forward or backward. The fixed point count in each fibre has mean one, second moment at most two and third moment at most five, by counting ordered distinct tuples of up to three points. Consequently the third moment of the sum divided by $m^3$ is at most $1+3/m+1/m^2$. For the exact coefficient expand $m(m-1)(m-2)+6m(m-1)+5m$.

With no singleton label there are at most three distinct physical labels. There are at most $3^6 n^3$ such words even without requiring closure. By (2) there are at least $m^4 h^6$ words in $I_3$. The deterministic bound $(N_+/m)^3\le h^3$ on these exceptional words therefore costs at most $3^6/m$. This step counts physical letters across the entire word and uses both the $m$ and $h$ factors. A bound conditional on each individual name word would not give this saving.

Finally $|x-1|^3\le(x-1)^2(x+2)=x^3-3x+2$ for $x\ge0$. Use the exact first moment and the third-moment upper bound to obtain (4). Markov gives the claim.

### Literature input and scope

For a uniform order-$h$ Latin table the fixed-size containment estimate is [Kopfová, Kwan, Montgomery and Petrova, Theorem 1.1, v2](https://arxiv.org/pdf/2611.24564v2#page=1). I checked its statement. At fixed size the finitely many overlap types and permutation symmetry give uniformity, and the conclusion applies to each of the sizes through 18. Hence (3) holds for 18-wise independent uniform Latin fillings by multiplying the probabilities on the at most 18 occupied base cells. This is one sufficient law. Independent uniform fillings already fit stronger local results on random relabellings, such as [lift profiles](../lift-profiles.md), by conditioning on or independently inserting random permutations. The point here is the deterministic return test and the more general joint containment hypothesis. No novelty claim is made for independent random fillings or for the external theorem.


## 3. Finite checks

[Integer checker](check_six_arm_returns.py) directly compares the sixth trace of the simultaneous-arm matrix with the word sum by squaring the entries of $AA^{\mathsf T}A$. The six comparisons cover one and two auxiliary arms on each of three small lifts, with the full unweighted auxiliary matchings. The enumeration over five lifts, including bases $S_3$ and $D_8$, checks the fifth-power constant, the count of legal words, the per-name first moment and the exceptional-word bound. Of 1,341,664 legal words, 398,592 change their trace under the switch of direction and 62,572 have no singleton. Exact convolution gives 77 checks of the permutation moment. These tests do not certify the limiting transfer or the containment input.
