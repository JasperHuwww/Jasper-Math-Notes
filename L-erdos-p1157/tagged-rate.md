# Rates for prescribed pivots and deterministic twisted products

[PROOF, provisional hand proof] We make the new tag comparison quantitative. In §2 the optimum rate of convergence is not known. Sections 1–2 only use one prescribed pivot at a time. Section 3 controls the joint profile over arbitrary partial bases.

## 1. Operator approximation by a genuine partition

All matrix operators use probability normalization. Suppose $|J|\le D$ on a product of two uniform $r$-sets, $0<\epsilon<1$. There are row and column partitions with at most $\exp(C_D/\epsilon^2)$ parts each for which the block average $P$ satisfies
$$
                       \|J-P\|_{\rm op}\le 4\epsilon
 \tag{1}
$$
provided $r\ge C_D\epsilon^{-4}$. The estimate survives further refinements with the same bound. Here is a proof to avoid a secondary logarithm from scalar quantization.

Write the singular expansion using real orthonormal systems $u_i,v_i$ and singular values $\sigma_i$. Retain $k$ terms with $\sigma_i>\epsilon$, so $k\le D^2/\epsilon^2$. The vector $w(x)=(\sigma_i u_i(x))_{i\le k}$ has Euclidean norm at most $D$ at every row, by Bessel on the row. Independently at each row and each coordinate round to one of the two neighbouring multiples of $\epsilon$ with unbiased probabilities. Call the error $h(x)$. The expected matrix of $\mathbb E_x h(x)h(x)^t$ is diagonal of norm at most $\epsilon^2/4$. The expected squared Frobenius deviation is at most $D^4/r$ by independence across rows and $\|h(x)\|^2\le k\epsilon^2\le D^2$. Thus some realization gives the empirical matrix norm at most $\epsilon^2$ for the stated $r$. Group rows by the rounded vector. There are at most
$$
 \#\{z\in\mathbb Z^k:\ |z|^2\le4D^2/\epsilon^2\}
 \le e^{4D^2/\epsilon^2}\left(\sum_{j\in\mathbb Z} e^{-j^2}\right)^k
$$
possibilities. For every unit input, the retained operator's output is within $\epsilon$ in $L^2$ of a function constant on these parts by the empirical matrix estimate. The tail has norm at most $\epsilon$. Thus for the row projection $U$, $\|(1-U)J\|\le2\epsilon$ also on any refinement. Obtain $V$ for the columns in the same way. The identity $J-UJV=(1-U)J+UJ(1-V)$ proves (1).

## 2. A single twisted field

For fixed $p,i,j$ as in [input counting §3](input-counting.md), order $r$, density $\delta$, each prescribed pivot has at least
$$
           \big(\delta^6-O_{p,i,j}((\log r)^{-1/4})\big)r^3          \tag{2}
$$
ordered boxes on exactly seven vertices. In particular for a sufficiently large fixed $C_{p,i,j}$ this gives at least $\delta^6 r^3/2$ whenever $\delta\ge C_{p,i,j}(\log r)^{-1/24}$.

In this section use the tag of the tested pivot, constant at every ordinary pivot. Weighted triple discrepancy with error $O(r^{-1/40})$ follows from [input tag discrepancy](input-tag-discrepancy.md), summing over the exceptional tags when using an ordinary pivot. The following spectral version of the diagonal estimate will be useful. For a real function $k$ on the two nonpivot coordinates set
$$
      v(k)=\max_e\|1_{T=e} k\|_{\rm op}.
$$
If $\|k\|_2=O(1)$ and $\|k\|_\infty\le L$ with $L\ge1$, the normalized count with $k$ on a cross, the other cross of bounded $L^2$ norm and both matched tests unit bounded satisfies
$$
              |\mathcal N|\ll v(k)^{1/2}+L r^{-1/80}.              \tag{3}
$$
Indeed the first Cauchy step of [Theorem Q, Lemma 2](theorem-Q.md) costs only the other cross's $L^2$ norm. The resulting eighth power is bounded by a constant times $\|W\Box k\|_2^2$. On the whole rectangle space each tag-matrix correlation is the trace of a product of four restricted matrices or their adjoints, bounded by two operator norms and two Hilbert–Schmidt norms, hence $O(v(k)^2)$. Removing the bad rectangles costs $O(L^4/r)$. The other modes contribute $O(L^8 r^{-1/10})$ to the squared norm by [input spectrum](input-spectrum.md) or by [fixed exponents §3](fixed-exponents.md) on the output. This proves (3).

For the mark $F$ apply §1 with $\epsilon=C/\sqrt{\log r}$ and $J_e=d1_{T=e}F$ simultaneously by refinement. Choose $C$ large enough depending on the fixed exponents so each common partition has at most $K=r^{1/1000}$ parts. Put $P_e$ equal to the independent block average of $J_e$. For
$$
                  k=F-\sum_e 1_{T=e}P_e
$$
we have $v(k)\le4\epsilon+O_d(K^2r^{-1/2})$, by (1) and the operator bound $O_d(r^{-1/2})$ on the centred tag indicators from trace orthogonality. Indeed on a tag $e$ the error is $(J_e-P_e)/d+(1/d-1_{T=e})P_e$ and $P_e$ has a bounded rectangle expansion with at most $K^2$ terms of coefficients at most $d$. Thus replacing the two crosses costs $O((\log r)^{-1/4})$ by (3), allowing the other cross bound $d$.

The following elementary comparison avoids any partition of the pivot. Write $X,Y$ for row and column parts, $s$ for the individual pivot, and
$$
 b_{s,e}(X,Y)=d\,\mathbb E_x 1_X(x)1_Y(M_s x)
                          1_{\{T(x,M_s x)=e\}} F(x,M_s x).
$$
Use as model $W(X,Y,s,e)$ the ratio of this mass to $\mu(X)\mu(Y)$ clipped at 1, with $\mu$ the uniform measure. The total clipping loss averaged in $s,e$ is $O(K^2 r^{-1/40})$. Indeed bound each excess by deleting $F$ and use the indicator of the positive excess in $s$ as the pivot test in weighted triple discrepancy. Before clipping the $s$-average of the ratio is exactly $P_e(X,Y)$. Also the $e$-average of the mass is the true marked matching mass on $X,Y$ at $s$.

At fixed $s$ expand the two projected crosses over the endpoint parts. Replace their common tag by an independent uniform tag using the bilinear cut bound against the two matched restrictions, costing $O_d(K^4r^{-1/2})$. What remains is exactly the model count of [tagged profiles §5](tagged-profiles.md) before clipping. Clipping all four factors only lowers it. The model density is at least $\delta-O(K^2r^{-1/40})$. Apply the sixth-power inequality there and the $O(r^2)$ intercalate bound to obtain (2).

## 3. Joint coloured statistics over an arbitrary base

For [tagged profiles §1](tagged-profiles.md) with the same twisted fibre, the error in the actual-to-model direction, even on each individual projected box and pattern, is
$$
                       O_{p,i,j,q}((\log r)^{-1/10}),              \tag{4}
$$
where $q$ is the fixed palette size. The reverse comparison holds in the averaged metric with error $O_{p,i,j,q}(r^{-1/160})$.

For the upper comparison take $\eta=C/\sqrt{\log r}$ and $\epsilon=\eta^{2/5}$, with $C$ sufficiently large. Construct the common model on each block by the untrimmed triple test with tolerance $\eta$ as in tagged profiles §2. Starting with trivial partitions suffices. At most $O_q(\eta^{-2})$ splits are used, so for $C$ large the total number of resulting atoms is at most $r^{1/1000}$. Transfer to the independent measure by weighted triple discrepancy. This gives triple test error $O(\eta)$ for each colour and tag. There is no common refinement over all the base edges.

For the crossed approximations use the truncation of the singular expansion at $\sigma_i>\epsilon$, without partitioning. Apply this to $J_e=d1_{T=e}F$ at the distinguished pivot, and $J=F$ at each ordinary pivot. Call the approximation $P_e$ or $P$. It has $L^2$ norm at most $d$ and is an inner product of two vector functions of norms at most $d/\sqrt{\epsilon}$ by Bessel on the rows and columns, splitting each $\sigma_i$ evenly between the two vectors. In particular its supremum is at most $d^2/\epsilon$.

We use two elementary consequences for a kernel $\langle u_x,v_y\rangle$ of unit vectors (or vectors of norm at most 1).

* Entrywise multiplication by it does not increase operator norm. Factor the product with an operator $D$ as the two coordinate-wise contractions and $D\otimes I$ in between, using the inner products at the output.
* It is an integral of signed products of two unary functions, with total absolute weight at most $\sinh(\pi/2)$. Add orthogonal spare spaces on opposite sides to bring the norms to 1 without changing the inner products. For a common standard Gaussian direction, the expected product of projection signs is $(2/\pi)\arcsin\langle u_x,v_y\rangle$ by uniform angle in the spanned plane, including endpoints by continuity. Apply the sine power series to this expectation times $\pi/2$, using independent directions in each power.

Thus each $P_e$ has a separated expansion of absolute weight $O_d(1/\epsilon)$. Also
$$
 v\left(F-\sum_e 1_{T=e}P_e\right)
                 \le\epsilon+O_d(r^{-1/2}/\epsilon)
$$
by the first consequence on the centred tag indicators. The residual has bounded $L^2$ norm, so (3) costs $O_d(\sqrt\epsilon+r^{-1/80}/\epsilon)$ for the two replacements. The other crossed test only needs bounded $L^2$ norm here.

Following [tagged profiles §2](tagged-profiles.md), remove the common tag condition at fixed pivot by expanding both $P_e$'s, at cost $O_d(r^{-1/2}\epsilon^{-2})$. The same expansions and the triple model replace the matched arms at cost $O_d(\eta\epsilon^{-2})$. Finally, integrating the fresh pivot sample at each crossed slot in the model gives a kernel differing in cut from $P_e$ by $O(\eta+\epsilon)$, since it is within $O(\eta)$ of $J_e$ in cut and the discarded tail has operator norm at most $\epsilon$. For ordinary pivots integrate the tag as well. In restoring these crossed probabilities, the other cross may still be a signed truncation, but as a function of the two frozen endpoints its absolute mean is at most $d$ by its $L^2$ bound. This restores both at cost $O_d(\eta+\epsilon)$. These errors prove (4).

For the reverse comparison, at ordinary pivots each actual tag indicator centred by $1/d$ has normalized cut norm $O(r^{-1/40})$ by weighted triple discrepancy. Its rectangular fourth moment is at most four times the cut norm by fixing two endpoints. Thus the original untagged diagonal estimate gives $O(r^{-1/160}+r^{-1/80})$ for replacing such a cross. At the distinguished pivot use tag equality and the bilinear cut bound $O_d(r^{-1/2})$ directly. Matched tags at a uniform pivot have $O(r^{-1/40})$ mean absolute discrepancy by the same triple test. The intercalate cost is $O(1/r)$ and the averaged random-colouring deviations are $O_q(r^{-1/2})$. This proves the reverse estimate in the averaged metric.
