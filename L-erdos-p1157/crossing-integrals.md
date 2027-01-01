# Star integrals with a shared label and a linear (H) estimate

[PROOF, provisional hand proof] This combines the [catalogue rounding argument](crossing-catalogue.md) with a small description of one-slot tests. It treats shared labels across a fixed number of different tables. The slots integrated at a fixed label have independent inputs. Section 5 identifies a further case where two inputs can first be identified.

## 1. Statement

Write $s$ for the common label, and use slots $(x_i,y_i,s)$ for $1\le i\le h$, where $x_i,y_i$ are separate variables in given $n$-sets. Denote the pair in slot $i$ by $z_i$. Each sparse slot has $\nu_i=n1_{T_i}$ with $0\le \nu_i$ and
$$
      \mathbb E_{x_i}\nu_i,\ \mathbb E_{y_i}\nu_i\le1
$$
pointwise in the remaining variables. In particular each label is allowed to give a partial bijection. For this integral we need no uniqueness between labels. Let $0\le K_i\le C$ be bounded reference densities with $C\ge1$ fixed. Use a finite list of such tables with repetitions allowed in the slots.

There is a deterministic catalogue of $\exp(o(n^2))$ unit-bounded tests such that the following holds if each $\nu_i$ agrees with its $K_i$ on the catalogue to $o(1)$ as in [catalogue rounding (2)](crossing-catalogue.md). For any splitting of each $\nu_i$ into a fixed number of nonnegative colours $\nu_{i,c}$ there are splittings $K_{i,c}$ of $K_i$ such that in
$$
   \mathbb E_{s,z_1,\ldots,z_h}\,
           a(s)\prod_i\nu_{i,c_i}(z_i,s)\ \prod_\ell f_\ell        \tag{1}
$$
one may replace all $\nu_{i,c_i}$ by $K_{i,c_i}$ at cost $o(1)$. The functions $a,f_\ell$ are bounded in modulus by one. Each $f_\ell$ is a function of one endpoint variable or of two endpoint variables from **different** slots, independent of $s$. All these functions are arbitrary, with uniform error. The same splitting works on every occurrence of a table, with a fixed input colouring, and in all tests of any fixed finite list of patterns. The catalogue can be chosen to deal with every fixed parameter list by slow diagonalization. Changes of variables among the three axes of a table are allowed provided the marginal bound holds in each requested orientation.

## 2. Short descriptions of completion tests

Remove one density from (1), fix its argument $(x,y,s)$ and average all remaining variables. Allow each remaining slot to have any nonnegative density with both one-endpoint averages bounded by $C$. Normalize each by dividing by $C$, so the resulting test $D(x,y,s)$ has modulus at most one. For a fixed number of slots and factors and fixed $\epsilon>0$, all such tests admit a common list of $\exp(o(n^2))$ uniform $\epsilon$-approximants. We include real and imaginary parts and negatives.

Here are details. In each remaining slot select two independent sets of endpoints, each position retained independently with probability $p=n^{-1/5}$. Restrict the density $\rho$ to the product of those sets and rescale by $p^{-2}$. While making this substitution in one slot, fix **all** the other variables. The slot sum has the form
$$
       n^{-2}\sum_{a,b}\rho(a,b,s)H(a,b),\qquad |H|\le1.
$$
The rescaled sum is unbiased. A single selection bit changes it by at most $1/(np^2)$ by the endpoint bounds. Concentration by exposing $2n$ bits gives probability at most $4\exp(-c_\eta n p^4)$ for an error above any fixed $\eta>0$. This follows also from the exponential argument of [catalogue rounding §2](crossing-catalogue.md) with this smaller difference bound. A union bound works over the polynomially many fixed other-variable choices and applies to the mass test $H=1$ as well. Choose sets of size at most $2pn$ with these properties. Telescoping costs at most $O_h(\eta)$ since each rescaled mass is at most $1+\eta$.

Next replace each restricted measure at each label by its mass times the empirical law of $\lceil C_{h,\eta}\log(2n)\rceil$ samples, with the constant also allowed to depend on the pattern. Zero masses require no samples. The same union bound over the fixed other variables works by the independent-sample exponential estimate. The functions being integrated for one slot with all others fixed have not changed. Again telescope. This keeps only $O_{h,\eta}(n\log(2n))$ sample pairs in each slot across all labels. Each binary factor needs a strip of size at most $2pn^2$, since at least one of its arguments belongs to a restricted slot. The unary factors and $a$ need at most $n$ entries each. Quantize the factor values and masses to fixed accuracy sufficiently fine for the desired total error, and project the final complex value onto the closed unit disk. The resulting records have $o(n^2)$ bits. This proves the assertion. This argument only samples fixed data to obtain a uniform approximant to its test. The list of all possible records is independent of the data.

## 3. Passing to arbitrary sublists

We include the dense comparison to specify the strength of the required catalogue. Take a slowly increasing collection of lists of real tests from §2 with errors tending to zero. Include the clipped maximum of the colour coordinates of every average of a bounded number of vector tests, each vector test having one nonzero entry equal to a signed real list member in any colour. Here clipping to $[-1,1]$ is automatic. Include the constant one. The number of tests is still $\exp(o(n^2))$, increasing the allowed number of terms and the list parameters sufficiently slowly.

For one table write $\nu,K$ for the densities. Suppose the vector of all list integrals of the splitting of $\nu$ cannot be approximated in maximum norm to error $\eta>0$ by that of a splitting of $K$. Separate it from the compact convex set of such vectors plus the closed maximum-norm ball of radius $\eta$. Normalize the separating coefficients to have sum of absolute values one. There is then a vector $J$ in the convex hull of the vector tests with
$$
           \eta < \mathbb E\sum_c \nu_c J_c
                          -\mathbb E K\max_c J_c
                      \le \mathbb E(\nu-K)\max_c J_c .
$$
Indeed the optimizing splitting of $K$ puts all mass on a maximizing colour pointwise. Approximate $J$ by the empirical average of $L$ independent tests from its convex representation. The expected integral under $\nu+K$ of the maximum coordinate error is at most $(1+C)q/\sqrt L$ for $q$ colours by variance. For fixed large $L$ this contradicts catalogue comparison. Thus all completion tests can be matched to $o(1)$, including those from arbitrary bounded companion densities appearing in a telescoping replacement of (1). Normalizing the other densities costs only a fixed factor. This proves §1 and also works for a single subtable by adding the omitted colour.

## 4. A power-one estimate for (H)

Let $T$ now be a partial Latin table with $K\le C$ admitting this comparison, and let $P$ denote any partial subtable. For any complex unit-bounded arrays $f,g$ on the two endpoint sets, let $f_s$ be the moved array through the $s$-matching of $P$, zero on undefined positions. Use the alternating box fourth power $b$. We obtain
$$
            \mathbb E_s b(g\overline{f_s})
                        \le C^4\min(b(f),b(g))+o(1).               \tag{2}
$$
Indeed use four slots. For slots one and two the relevant row coordinates are $x_1,x_2$, and for three and four the relevant column coordinates are $y_3,y_4$. The two arrays in the product give the four-corner tests of $g$ on these coordinates and of $f$ on $x_3,x_4,y_1,y_2$ with the appropriate conjugations. Each of the eight factors is admissible in §1. After replacement by the dense sublist model, fix $s,x_3,x_4,y_1,y_2$. The remaining $g$ box has four separate weights in $[0,C]$, one per variable. Its modulus is bounded by $C^4 b(g)$ by two applications of Cauchy, or by trace Hölder with four normalized Schatten-four norms and four bounded diagonal matrices. Exchange the two groups for the $f$ bound.

With $h_f=\Box f$ the alternating corner product and $W_P$ the mean simultaneous matching move on ordered rectangles,
$$
       \boxed{\quad\|W_P h_f\|_2^2
             =\mathbb E_{s,t} b(f_t\overline{f_s})
                      \le C^4 b(f)+o(1).\quad}                    \tag{3}
$$
Use (2) with $g=f_t$ at fixed $t$. The error is uniform over these arrays. The catalogue thus upgrades the qualitative hereditary (H) conclusion of [crossing composition](crossing-composition.md) to a fixed linear bound at every fixed coverage loss, using the bounded fractional weights in [crossing cycles §5](crossing-cycles.md). For a partial Latin subtable of the union use the sum of the reference densities and the two sparse measures. In §2 the sparse endpoint averages are then bounded by two, and one may split the summed density to select just one copy at overlapping triples. The bound $C$ in (3) is for the summed reference.

## 5. Separate rotations

More generally use at each $s$ two partial injections, one mapping rows to rows and one columns to columns. Suppose both of their matching measures admit the comparisons of §1 at this pivot, each with a reference bounded by $C$. Then the pullback of $f$ by the two injections in place of $f_s$ still gives (2). Take two independent row slots and two independent column slots. The four factors of $g$ use their input endpoints and the four factors of $f$ use their output endpoints. This explains why the shared $s$ need not be resampled.

In the $k$-cycle constructions of [crossing composition §6](crossing-composition.md) these injections include all nonidentity powers of $\pi_s$ on the rows and all their conjugates $M_s\pi_s^j M_s^{-1}$ on the columns. For a prescribed triple of two **distinct** endpoints and a label, either slot pins two distinct arms. Equal endpoints are impossible. Thus the same $O(n^{k-2})$ candidate count and (2) of [catalogue rounding](crossing-catalogue.md) apply even though different labels can supply the same pair. In particular let $f_{i,s}$ be the moved array through shift $T_{i,s}=M_s\pi_s^i$, allowing the original shift zero. For $i\ne j$ modulo $k$ we have
$$
                \mathbb E_s b(f_{i,s}\overline{g_{j,s}})
                          \le C^4\min(b(f),b(g))+o(1).             \tag{4}
$$
Indeed change variables by the first matching involution on its rectangular domain. The second move after this change sends rows by $\pi_s^{i-j}$ and columns by $M_s\pi_s^{j-i}M_s^{-1}$. The normalized box power is unchanged, since the maps just permute the two endpoint sets on their domains and interchange the roles of the axes. All assertions hold also for the three-cycle outputs of §4 with fixed loss. Formula (4) includes a mixed test against the original matching even if it fails (H) on its own.

**Coefficient update, 2027-01-01.** [Linear cap §§1–4](crossing-linear-cap.md) improves the coefficient in (2) and (3) to $C$ with unary tests on the catalogue, sharp at every integer cap for partial Latin tables. Sections 5–6 there give a separate proof from (H) and an upper box condition.
