# Arbitrary marks from higher moments of uncoloured rectangle words

[Provisional hand proof for independent review.] This is a deterministic transfer from a group table to a full Latin lift. The host test below makes no reference to a colour class. It uses a single prescribed matching orientation and does not require the other two orientations to pass any tests.

**Update.** Section 6 reduces the moment assumption to (9), with the weaker mixed version (10) also sufficient. In particular $h\Delta=o(k)$ works. Sections 1–5 give the direct proof with no preliminary cut approximation. [Longer return words](six-arm-returns.md) uses sixth traces to remove the aspect restriction in a local random model.

## 1. Statement

Let $G$ have order $m\to\infty$ and $k$ conjugacy classes. A full Latin table $T$ of order $n=mh$ has exact balanced group names if each of $X,Y,Z$ has $h$ points per name and
$\overline x\,\overline y=\overline{T(x,y)}$.
Take $Z$ as pivot. Each base cell is itself filled by a Latin table of order $h$, with no independence assumption. Let $N(w)$ be the number of ordered rectangles of $T$, allowing repetitions, with the physical output word
$$
                     w=\begin{pmatrix} z_1&z_4\\z_2&z_3\end{pmatrix}.
$$
Write $I$ for the physical words whose names $\ell_i=\overline z_i$ satisfy
$$
       \ell_3=\ell_2\ell_1^{-1}\ell_4=\ell_4\ell_1^{-1}\ell_2 .
$$
Thus the names are legal in both orders. There are $m^2k$ name words, by choosing $\ell_1$ and a commuting pair, and $|I|=m^2kh^4$. Take the uniform law on this set, including all $h^4$ choices independently for each name word. Assume for every fixed positive integer $r$ that
$$
                 \mathbb E_{w\in I}|N(w)/m-1|^r=o(1).             \tag{1}
$$

Assume the base family has a uniform positive density bound at this pivot. For every fixed $\alpha>0$, any set of density at least $\alpha$ in the group table has at least $c(\alpha)m^3$ ordered occupied squares, i.e. rectangles with all four positions occupied and with equal outputs at the two specified matched positions. Trivial choices can be included. For example take abelian groups or the products in [product steps §§1–5](product-steps.md) under the inputs given there.

**Claim.** Every subset of $T$ of fixed positive density has $\Omega(n^3)$ distinct four-sets on at most seven physical vertices at this pivot. The constants are uniform over all marks, including marks selected after seeing all the entries. They work for all sufficiently late terms of the sequence. In particular any fixed finite palette works. We can insist on nontrivial projected squares. We need neither a colour excess bound nor a prediction of the colour from one vertex.

More generally, without assuming the base bound, for each fixed $\delta_0>0$ the lower bound in (8) below transfers a base extremal count at density $\delta_0^2/2$. Only finitely many moments to fixed accuracies are needed for a fixed positive target. The all-orders formulation avoids quantifying the loss in degree. No such input about an arbitrary sequence of lifts is asserted.

For a convenient sufficient condition put $\mathcal N=\sum_w N(w)^2$ and $\Delta=\mathcal N/n^4-m$. By [crossed name mixing (2)](crossed-name-mixing.md),
$$
       \mathbb E_I |N(w)/m-1|^2\le\Delta/k .
$$
Indeed on the one-way support the full host has mean $m$, so the square deviation there sums to exactly $n^4\Delta$. Also $N(w)\le n$ by fixing one row. Consequently $\Delta h^C=o(k)$ for every fixed $C\ge0$ suffices for (1). In particular $\Delta=O(1)$ and $h=k^{o(1)}$, with $k\to\infty$, suffice. [Named lifts §§1–2](named-lifts.md) supplies full hosts in this range even with unbounded $h$. This consequence can also be used for bounded $h$, where direct representative selection would already suffice. The proof does not cover all lifts with just $\Delta=o(k)$.

## 2. Two root laws and products of tests

For a physical label $z$ of name $\ell$ let $L_z(x,y)=1_{\{T(x,y)=z\}}$ and $C_\ell(x,y)=1_{\{\overline x\,\overline y=\ell\}}/h$. These are doubly stochastic matrices. We use the uniform law $\mu$ on compatible triples $(x,y,z)$, equivalently $z$ uniform and then $(x,y)$ of law $C_\ell/n$. The true law $\nu$ samples $z$ uniformly and then $(x,y)$ of law $L_z/n$. Both have uniform product marginal on $x,y$. Put
$$
       \Pi f(x,y,z)=\mathbb E_{z':\,\overline z'=\ell} f(x,y,z').
$$
This is conditional expectation given $x,y$ under $\mu$ only. At a true triple it still denotes averaging over the entire name fibre.

Let a test $D$ be of the form
$$
   D(x,y,z)=\frac1n\sum_{u,v} f(x,v)g(u,y) W_z(u,v),
       \qquad |f|,|g|\le1,\qquad
       |W_z|\le L_z\quad\text{or}\quad |W_z|\le C_{\bar z}.         \tag{2}
$$
The choice of upper envelope is fixed per test. These are unit-bounded. They use the opposite arm with arbitrary weights, including on all compatible triples in the second case. Compare [short certificates §§4,7](../short-certificates.md) for the corresponding dense-root method and [transitive lifts §§2–5](../transitive-lifts.md) for a base comparison with several classes. Here both crossed cells will retain their actual marks.

The main assertion is that for each fixed total number $t$ of factors the two laws have $o(1)$ discrepancy, uniformly on
$$
            \prod_{i\in B_0}D_i \ \prod_{j=1}^s
                      \Pi\left(\prod_{i\in B_j}D_i\right),        \tag{3}
$$
where the $B_j$ partition $[t]$, with $B_0$ possibly empty. Each parenthesized group shares a single resampled physical label, independent across groups given the common name. The root group uses the actual root label. Allowing (3) will ensure overlap of the dense model with the actual pair mark. The case $t=0$ is exact.

## 3. The trace on several simultaneous arms

Let $t\ge1$. Choose a uniform name $\ell$ and independent uniform physical labels $z_0,\ldots,z_s$ in its fibre. Write $j(i)$ for the group of test $i$. Use the operator with row coordinates $(x,v_1,\ldots,v_t)$ and column coordinates $(y,u_1,\ldots,u_t)$
$$
      A=\mathbb E\ (L_{z_0}-C_\ell)
                                  \otimes\bigotimes_{i=1}^t W_{z_{j(i)},i}^{\mathsf T}.
$$
The difference of expectations of (3) is the bilinear pairing of $A$ with $\prod_i f_i(x,v_i)$ on rows and $\prod_i g_i(u_i,y)$ on columns, divided by $n^{t+1}$. In particular these products are separately bounded by one. The support lies in the support of
$$
        P=\mathbb E_\ell C_\ell\otimes(C_\ell^{\mathsf T})^{\otimes t}.
$$
Use unnormalized traces. Put $K_t=m^{t-1}k$. Then
$$
        \|P\|_{S_4}^4=K_t,\qquad
        (P P^{\mathsf T}P)_{\mathbf x,\mathbf y}
                       = K_t/n^{t+1}\quad\text{on the support of }P.      \tag{4}
$$
Indeed on base names the row invariants are $j_r j_1^{-1}$ for $2\le r\le t$, where $j_r=\overline{v_r}$. They equal $i_r^{-1}i_1$ on the column side, where $i_r=\overline{u_r}$, since $i_r j_r=\ell$. For each of the $m^{t-1}$ choices of the invariant list, the remaining name graph is the ordinary crossing on $(\bar x,j_1)$ and $(i_1,\bar y)$. The extra names are forced. Lift each name tuple by $h^{t+1}$ copies with uniform averaging. The third power on the base crossing is $k/m^2$ on the support by [crossed name trace §1](crossed-name-trace.md). This gives (4). Hence the discrepancy is at most
$$
                           \|A\|_{S_4}/K_t^{1/4},                 \tag{5}
$$
by pairing with $P P^{\mathsf T}P$ between the diagonal test matrices and using the four-factor Schatten inequality as in [crossed name mixing §1](crossed-name-mixing.md). The common support is essential.

To evaluate $\operatorname{tr}(A A^{\mathsf T} A A^{\mathsf T})$, sample four independent copies of all the data used in defining $A$. For each group $j$ they give a word $w_j$ in the displayed order of §1. The root trace is zero outside the one-way name support. Inside it, it is **exactly** $N(w_0)-m$. Indeed $C_\ell$ is the name action on the subspace constant on each fibre and zero on its orthogonal complement. Each $L_z$ and its transpose preserve the corresponding two summands between the two spaces. Removing the constant-on-fibres summand removes precisely the trace $m$ on this support. The four matrices in each auxiliary trace occur in transposed order, so its absolute value is at most $N(w_{j(i)}^\top)$ in the sparse case and $m$ in the dense case, both zero for incompatible transposed names. This uses entrywise domination inside the trace after taking absolute values. All terms therefore vanish outside the **two-way** name support.

The probability of that support for four independent name draws is $k/m^2$. Multiplying by $m^{t+1}$ gives exactly $K_t$. Consequently
$$
 \frac{\|A\|_{S_4}^4}{K_t}\le
   \mathbb E\left[|N(w_0)/m-1|\,
        \prod_{i\text{ sparse}} N(w_{j(i)}^\top)/m\ \middle|\ I\right]=o(1). \tag{6}
$$
Here conditioning is on the common name word. Each $w_j$ and each $w_j^\top$ has the uniform law on $I$ after this conditioning event, though the words need not be independent. Apply Hölder with exponent $t+1$ to all factors, padding by ones. Equations (5) and (6) prove (3).


## 4. A matched-root model with overlap

Let $M(x,y)\in[0,1]$ be the mark, $\delta=\mathbb E_{x,y}M(x,y)$. For every fixed $\epsilon>0$ and all sufficiently late terms there is a function $F(x,y,z)\in[0,1]$ on compatible triples such that
$$
 \begin{split}
   |\mathbb E_\nu M D-\mathbb E_\mu F D|&\le 2\epsilon
                       &&\text{for every test (2)},\\
   |\mathbb E_\mu F-\delta|&\le 2\epsilon,\\
   \mathbb E_{x,y} M\Pi F&\ge\mathbb E_{x,y}(\Pi F)^2-2\epsilon
                                      \ \ge\ \delta^2-6\epsilon .          \tag{7}
 \end{split}
$$
In the last line suppress the unused argument of $\Pi F$. Testing just the mass of $F$ would not ensure the last conclusion.

Here are details of the uniformity needed in the construction. Start with zero and allow a bounded number of updates
$$
                  F\mapsto \operatorname{clip}_{[0,1]}(F\pm\epsilon D),
$$
where $D$ is a test (2), the constant one, or the current $\Pi F$. For any fixed length, every expression so obtained, as well as its product with one further allowed test, has $o(1)$ difference of expectations under $\nu,\mu$, uniformly over the choices. To see this approximate all clippings uniformly by real polynomials on a fixed interval containing the arguments, for instance $[-3,3]$ when $0<\epsilon<1$. One elementary construction is the expectation of the clipped value at a rescaled binomial sample mean. The approximation error is at most three divided by the square root of the degree by the variance bound. Averaging $\Pi$ is a sup-norm contraction, and by induction through the finite expression the total error can be made arbitrarily small. For fixed error the approximating polynomials involve boundedly many terms with bounded coefficients. Products of expressions (3) are of form (3). Taking $\Pi$ of (3) takes just its unprojected group inside one further average, since all other groups already depend only on $x,y$. This proves the assertion by (3), taking the approximating accuracy to zero last.

At the current $F$ if the $\nu$-pairing of $M-F$ with one of these allowed tests has absolute value above $\epsilon$, use the corresponding update with the sign giving positive pairing. The potential $\mathbb E_\nu(M-F)^2$ drops by at least $\epsilon^2$ since clipping cannot increase distance to $M$. Therefore there are at most $\lceil\epsilon^{-2}\rceil$ updates. On termination replace $\mathbb E_\nu FD$ by $\mathbb E_\mu FD$ using the preceding uniform assertion at error at most $\epsilon$. This proves the first two bounds of (7). With $D=\Pi F$, the term $\mathbb E_\nu M\Pi F$ uses exactly the uniform pair law, and $\mathbb E_\mu F\Pi F=\mathbb E_{x,y}(\Pi F)^2$. Jensen and $|\mathbb E_\mu F-\delta|\le2\epsilon$ finish the proof. Only this pivot and the mark itself are used.

## 5. Sampling a common base mark

Let $Q(M)$ be the sum of products of the four marks over all ordered descriptions with matched positions $(x,y)$ and $(u,v)$ and crosses $(x,v),(u,y)$ at the chosen pivot. Allow repetitions. For a common physical $z$ draw the matched pairs independently according to $L_z/n$. This gives exactly $Q(M)/n^3$ in expectation. Replace each matched sampling measure, including its factor $M$, by the measure $C_{\bar z}F(\cdot,\cdot,z)/n$. Leave the crosses at their **actual** values. The total error is at most $4\epsilon$ by (7). Indeed the other arm gives (2) with $W_z=L_z M$ on the first replacement and $W_z=C_{\bar z}F$ on the second, up to relabelling the two row and column variables. The tests on the crosses are $M$.

Draw one independent uniform physical representative $x_i,y_j,z_\ell$ in every name class on the three axes. On the group table take the random base mark
$$
                  U(i,j)=M(x_i,y_j)F(x_i,y_j,z_{ij}).
$$
The expected base density is $\mathbb E M\Pi F$. Each nontrivial projected square has two different row names, two different column names and one common matched label name. Consequently the expected product of its four $U$ values is at most its contribution to the replaced count, conditionally on these base data. Simply drop the $M$ factors at the matched pair and the $F$ factors at the crossed pair. The remaining five representative variables are independent uniform on their respective fibres, exactly as in the two replacements with the common $z$. A repeated name at either unused output does not matter. This comparison is why the overlap in (7) suffices. There is no assumption of independence between different base squares.

For clarity fix $0<\delta_0\le\delta$ and choose $6\epsilon\le \delta_0^2/4$. Given the representatives, independently retain each cell with probability $U(i,j)$. The expected density is at least $3\delta_0^2/4$, so with probability at least $\delta_0^2/4$ the density is at least $\delta_0^2/2$. Let $c_G(\alpha)$ be the minimum ordered occupied count divided by $m^3$ among base sets of density at least $\alpha$. At most $m^2$ ordered descriptions are trivial. Distinct slots in every other description round independently. Thus
$$
        Q(M)/n^3\ \ge\
           \tfrac14\delta_0^2 c_G(\delta_0^2/2)-1/m-4\epsilon.     \tag{8}
$$
If counting only descriptions with nontrivial projection, subtract a further $1/m$ for the physical descriptions with trivial projection. Their total mass is at most $1/m$ by the independent row-name choices. Choose $\epsilon$ small enough in terms of the base lower bound. Four distinct entries have bounded multiplicity, and the two matched entries share a physical vertex. This gives the claim in §1.

The proof is for each prescribed orientation in which the hypotheses hold. We have not deduced such a transfer from a base theorem guaranteeing a choice of some orientation only. Nor have we proved (1) from second moments without another assumption. The use of $t$ simultaneous arms and of the projection of the current model in (7) is specific to this argument.


## 6. Reduction to the third moment

[Provisional strengthening.] The conclusion (8) up to an arbitrarily small error needs just
$$
     \boxed{\quad \mathbb E_I |N(w)/m-1|^3=o(1).\quad}               \tag{9}
$$
In fact it suffices to have the two bounds
$$
     e_0=\mathbb E_I|N(w)/m-1|=o(1),\qquad
     e_2=\mathbb E_I |N(w)/m-1|\big(N(w^\top)/m\big)^2=o(1).       \tag{10}
$$
Condition (9) implies (10) by Hölder. A simple sufficient condition for (9) is $\Delta h=o(k)$ by §1. In particular with $\Delta=O(1)$ we can now take any $h=o(k)$. This uses information on the **uncoloured host only**.

Call the tests in (2) sparse or dense according to the choice of majorant $L$ or $C$ for the opposite arm. Two consequences of (6) are important.

* For products (3) consisting entirely of dense tests of any fixed length, (5)–(6) give discrepancy at most $e_0^{1/4}$. Thus §4 supplies $F$ with all of (7) for **dense tests only**, including the overlap with $M$.
* For every sparse test $D$, take both factors in the root group and apply (5)–(6) at $t=2$. Then $|\mathbb E_\nu D^2-\mathbb E_\mu D^2|\le e_2^{1/4}$. We will not use longer products of sparse tests.

### 6.1. Controlling one crossed position

For a real unit-bounded array $f$ on $X\times Y$ define
$$
 \begin{split}
  c_X(f)&=\mathbb E_i\sup_{|a|,|b|\le1}
      \left|\mathbb E_{x\in X_i,\,v\in Y} f(x,v)a(x)b(v)\right|,\\
  c_Y(f)&=\mathbb E_j\sup_{|a|,|b|\le1}
      \left|\mathbb E_{x\in X,\,v\in Y_j} f(x,v)a(x)b(v)\right|.
 \end{split}
$$
The optimizers may vary with the name outside the supremum. In (2), for either choice of arm,
$$
            \mathbb E_\mu D^2\le c_X(f).               \tag{11}
$$
Indeed at fixed $z$ and row name $i$, the law under $\mu$ is that of independent $x\in X_i$ and $y\in Y_{i^{-1}\ell}$. With $y$ fixed we have $D=\mathbb E_v f(x,v)b(v)$ for $b(v)=\sum_u W_z(u,v)g(u,y)$ of modulus at most one. Testing by $a(x)=D(x,y,z)$ proves (11).
Consequently in a full four-slot test with two sparse arms, each bounded by the matching law, the absolute value of the count normalized by $n^3$ is at most
$$
                 \big(\min(c_X(f),c_Y(f))+e_2^{1/4}\big)^{1/2} .    \tag{12}
$$
For the row bound use Cauchy in $\nu$ on the first matched arm, then the second-moment discrepancy and (11). To obtain the column bound, **choose the other matched arm as the root and transpose the entire table**. Now $f$ again touches the root row, in the transposed convention. Transposing interchanges $N(w)$ and $N(w^\top)$ in the formula, leaves $I$ invariant and preserves (10) by changing $w$ to $w^\top$. Equivalently use the opposite group. We do not assert both bounds for the same conditional second moment. With two dense arms the same argument using just $\mu$ gives (12) with zero error. In each application any one crossed slot can be tested, since the two arms can be interchanged.

### 6.2. Successive approximations

For fixed $\tau>0$ first partition every $X_i$ separately into at most $K(\tau)$ pieces so that, writing $P_X$ for the resulting row average of $M$ at each individual column,
$$
                        c_X(M-P_X)\le \tau.
$$
This is ordinary energy increment on $X_i\times Y$. Use tests with two signs by extremality. A violation permits splitting every current row piece by the row sign, so the new projection contains the witnessing product. The normalized squared projection norm increases by more than $\tau^2$ and is at most one. Taking $K(\tau)=2^{\lceil1/\tau^2\rceil}$ suffices. Next partition every $Y_j$ by the analogous argument applied to **$P_X$**, obtaining its column average $P$ with $c_Y(P_X-P)\le\tau$. The row averaging property is preserved. Thus
$$
                 P(x,v)=p_{\overline x,\overline v}(a(x),b(v))
$$
for two tag maps with at most $K(\tau)$ values each, with arbitrary functions $p_{ij}$ on the tags in $[0,1]$. The tags can depend on the whole mark. There is no assumption of uniform frequencies.

Replacing both actual crosses $M$ by $P$ in the count with two sparse arms costs at most $4(\tau+e_2^{1/4})^{1/2}$ by four applications of (12). Both changes to each cross telescope through $P_X$. With two dense arms the reverse replacements cost at most $4\sqrt\tau$.

### 6.3. Replacing the matched arms

When both crosses are $P$, an opposite sparse test (2) with $f(x,v)=P(x,v)$, $g(u,y)=P(u,y)$ is a sum of at most $K(\tau)^2$ **dense** tests (2). For each pair of possible opposite tags $r,s$ define
$$
    H_{i'j'}^{rs}(z)=\frac1h\sum_{u\in X_{i'},\,v\in Y_{j'}}
                          W_z(u,v)1_{\{a(u)=r,\ b(v)=s\}}
                \qquad (i'j'=\bar z).
$$
This is bounded by one, since a compatible block contains $h$ edges of the matching. For this summand put
$$
     \widetilde W_z(u,v)=C_{\bar z}(u,v) H_{\bar u,\bar v}^{rs}(z)
$$
on the support of $C_{\bar z}$, zero elsewhere. Use the crossed tests
$p_{\bar x,\bar v}(a(x),s)$ and $p_{\bar u,\bar y}(r,b(y))$. At each compatible block their product is now constant in the internal opposite pair. Summing $\widetilde W_z$ over this block gives $h H_{i'j'}^{rs}(z)$, exactly the original weight with those tags. This proves the claimed decomposition without dividing by the size of any tag class.

Use the dense-only model of §6 at accuracy $\epsilon$ built for $M$. The first matched replacement with the other arm sparse costs at most $2K(\tau)^2\epsilon$ by the decomposition. The second costs at most $2\epsilon$ by the dense case of (7). Undo both crossed approximations in the dense count using §6.2. The representative argument of §5 now applies unchanged, since (7) still gives the same overlap with the original $M$. In place of (8) we obtain for $6\epsilon\le\delta_0^2/4$
$$
 \frac{Q(M)}{n^3}\ge
     \frac{\delta_0^2}{4} c_G(\delta_0^2/2)-\frac1m
       -4(\tau+e_2^{1/4})^{1/2}-4\sqrt\tau
       -2(K(\tau)^2+1)\epsilon .                                \tag{13}
$$
Choose $\tau$ small first, then $\epsilon$ small, then take large orders. This proves the claimed strengthening.

### 6.4. A limitation of the third moment

For every such table take the words with $z_1=z_4$ and $z_2=z_3$. They and their transposes are legal and both multiplicities are exactly $n$ by Latin uniqueness. The contribution to $e_2$ just from these $n^2$ words is
$$
                \frac{n^2}{m^2 k h^4}(h-1)h^2=\frac{h-1}{k}.     \tag{14}
$$
In particular (10) entails $h=o(k)$ along sequences with $k\to\infty$. This explains a real limitation of the fourth trace used for the sparse second-moment comparison. It is not a necessary restriction on lifts with supersaturation.

## 7. Exact checks

[Finite checker](check_bundled_arms.py) verifies the unnormalized fourth traces by forming the simultaneous-arm matrices directly on six Latin lifts, including nonabelian bases. The 12 traces agree with the contraction of the two opposite words. Omitting transpose changes 2,104 summands in these runs. The checker verifies the third-power support identity for one to three auxiliary slots, signed second moments, a shared name with an independently resampled label, a dense auxiliary slot, the contribution (14) as a lower bound and 1,255 exact tag contractions. It does not verify the limiting model selection or the base recurrence inputs.
