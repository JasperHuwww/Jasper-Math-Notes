# Joint comparison of the entire tagged record

[PROOF, provisional hand proof] The uniform comparison on $M\times[J]^b$ gives more than separate statements about its visible projections. In particular a colouring chosen after seeing all the tags can be matched on **one** model including the old matching data. There is also a class of sparse tests of old configurations independent of the catalogue proof.

## 1. Common colours

Take the extension in [tag four §§5–6](tag-four.md) or either sequential extension with the two-sided test estimate. Pad every part to $J$. On tuples of an original entry $e$ and a vector $a$ of tags put
$$
     \mu(e,a)=J^{-2}1_{a=t(e)},\qquad \rho(e,a)=J^{-2-b}.
$$
These are masses, not densities. Their common total is $|M|/J^2$. Split one of them into a fixed number of nonnegative colours. It is possible to split the other with $o(1)$ difference on all of the following integrals. Starting with a model splitting of $\rho$, the resulting splitting of $\mu$ may be a genuine assignment of one colour per entry. Fixed finite extra types on original entries can be retained literally by imposing the catalogue separately on their sublists.

Each slot chooses one distinguished coordinate. Call its value $s$. For fixed $s$ the slot measure is the corresponding colour mass with this coordinate fixed, multiplied by $J$. Its total is at most one, and its marginal at any given single other endpoint value is at most $1/J$. Indeed for $\mu$ use linearity. For $\rho$ use the same bounds on old names and uniformity on new ones. These statements also hold for slots of different orientations. Take the uniform mean in $s$ and a product of any fixed number of slot measures with distinct variables, multiplied by any fixed number of unit-bounded factors of the following forms.

* A function of $s$ or of one endpoint.
* A function of a single endpoint from each of **two different slots**, independent of $s$.

Allow fixed identifications of the pivot sets by permutations. External slots with the same marginal bounds can be left unchanged. One choice of colour masses works simultaneously for the fixed patterns, uniformly over these functions and external slots. Thus at an old pivot one retains the entire original matching with a vector of uniform independent new tags, and at a new pivot one retains a uniform original entry in each slot with the remaining new tags independent. Both statements use the same colour weights, which may depend on the entire record. The original matching need not have (H).

## 2. Completion lists

Here are details generalizing [crossing integrals §§2–3](crossing-integrals.md). Remove one slot and treat its full record as argument of the resulting completion function. In each other slot with $r$ endpoints sample a strip on each endpoint independently with probability $p=J^{-1/(2r+1)}$ per point. Restrict its mass to the product and rescale by $p^{-r}$. At any fixed values of all the other variables the expected slot integral is unchanged and each of the $rJ$ bits has sensitivity at most $1/(Jp^r)$. The exponential estimate at fixed accuracy has exponent of order $Jp^{2r}$, enough for a union bound over the polynomially many fixed choices including $s$. Include total masses. Thus the strips can have size at most $2pJ$ with all these approximations. Replacing the slots one by one costs a bounded multiple of the requested accuracy since the new total masses are bounded by one plus the accuracy.

Approximate each resulting slot at each $s$ by its mass times the empirical distribution of $O(\log J)$ samples, as in the two-endpoint proof. Record the samples and the masses at fixed precision. The functions involving other slots need only their values on the sampled strips. Each binary factor therefore needs at most $o(J^2)$ bounded-precision values, even if its other endpoint is completely free. No arbitrary binary array is needed on the argument slot alone. Thus for each fixed tolerance there is a uniform list of $\exp(o(J^2))$ approximants. Round to the unit disk, take signed real and imaginary parts, and choose parameters by a slow diagonal.

Pull all orientations back to $(e,a)$ in the same list. Include also the maximum over colours of coordinates of empirical averages of signed tests placed in individual colour coordinates, with the number of terms increasing sufficiently slowly. Total-measure comparison then implies splitting comparison in both directions. Indeed separation from the convex set of attainable lists in the maximum norm by a gap $\eta$ would produce a convex average $T$ of these vector tests with
$$
              \eta<\int \max_c T_c\,d(\mu-\rho)
$$
or the opposite sign. Replace $T$ by an empirical average of $L$ tests. The expected integrated maximum error against $\mu+\rho$ is at most $2q/\sqrt L$ for $q$ colours. This contradicts the total-measure comparison at sufficiently large fixed $L$. Round the output on $\mu$ if requested, independently on each entry. Each list integral has bounded-difference cost at most $2/J^2$ per entry, sufficient for the whole list. Replacing slots successively now proves §1. The factor $J$ in the slot measure cancels exactly against the pivot average.

## 3. Coloured square profiles

Use one common record colouring and form the induced coloured tables on all triples of coordinates. In the model take their marginal measures from §1, or equivalently their densities relative to uniform triple measure. For each triple containing at least one new axis the total model density is bounded by one. On the original triple it is $J1_M$. Every two-coordinate marginal density is bounded by one.

One can compare all the colour masses and square counts in [crossing profiles (1)](crossing-profiles.md) simultaneously, allowing the four projected tables and axis permutations to be chosen separately, whenever **at least one matched arm is a triple containing a new axis**. This includes crosses read from the original projection in the very same record colours. The approximations go in both directions. First replace both matched arms by §1 with the two crossed marginal densities as binary factors. Each crossed marginal agrees with its model in cut norm by the one-slot tests (take one coordinate as pivot). To replace a crossed marginal, fix the pivot and one endpoint of the bounded model arm, choosing the endpoint absent from this marginal. The remaining factors separate on the two variables of the marginal after integrating the unused endpoint of the other arm. Their bounds are one by the pointwise density bound on the model arm and the single-endpoint bound on the other. Thus the cut error suffices. No cut hypothesis is used on the original input. We make no such deduction for crossed marginal replacement when **both** matched arms are original.

For example, with just one tag choose the visible projection $(x,y,t)$ and pivot $t$. If $F$ is the old $(x,y)$ shadow, the total uncoloured ordered success count divided by $J^3$ is
$$
                          b_\square(F)+o(1).
$$
Here $F$ is padded to $J$ in both variables. At the old pivot $x$ on this same projection it is
$$
                \mathbb E_{x,y,y'}F(x,y)F(x,y')d(y)d(y')+o(1),
           \qquad d(y)=\mathbb E_x F(x,y).
$$
These follow directly from the reference density $F(x,y)$. Loops cost $O(1/J)$. The projection has no Pasch because it uses the tag. Hence nontrivial successes are on exactly seven projected points. The missing old coordinate can be different at all four records. These successes do not certify a witness before projection.

## 4. Prescribed tests on sparse configurations

For the resampling construction one can also test many original configurations which are not products at a common pivot. Let $\mathcal D$ be a weighted list of ordered tuples of distinct original entries, of bounded length, with total absolute weight at most one. Suppose the absolute weight involving any one entry is at most $C/n^2$ for a fixed $C$. On each tuple permit **any** prescribed unit-bounded function of that tuple and of the full tag vectors there. The weighted sum has error $o(1)$ from the prediction with independent uniform vectors. This holds simultaneously for any prescribed $\exp(o(n^2))$ such weighted lists. If entries repeat, first collapse equal positions and use the same tag vector there. This is a prescribed-list assertion, without postselection of arbitrary functions on the tags.

To prove this, use the common event $\mathcal G$ of [tag resampling §4](tag-resampling.md). The Hamming continuity estimate holds for every such sum since altering $m$ entries changes each by at most $2Cm/n^2$. Thus the concentration there applies on the full list. To compare conditional means, the law after repair conditional on $\mathcal G$ is invariant under palette permutations, by using a fixed event order for repair. At any given pair of distinct entries the probability their names agree in a designated coordinate at any observed state is at most $e^{1/2}/J$ by (3) there, before conditioning. Conditioning on $\mathcal G$ costs at most $4/3$. For a fixed tuple the repaired distribution conditional on all names being distinct within each axis is exactly the product of uniform ordered injections, by the independent permutation symmetries. Its expectation therefore has $O(1/J)$ error from the independent prescription for bounded length. The change back to the prefix costs at most $2C$ times the expected repair fraction conditional on $\mathcal G$, which can be made arbitrarily small. The common probability and diagonalization argument in tag resampling finishes the proof.

In particular this works on the $n^3$ scale for loose triangles and old witnesses since an entry belongs to only $O(n)$ of either. For triangles, two prescribed different meetings on the fixed entry and one new entry leave a bounded list for the third. For four-set witnesses, choose the orientation with a repeated diagonal label. For a fixed matched entry the other matched entry has at most $n$ choices, and for a fixed crossed entry each repeated label determines both matched entries. This use of symmetry averages the **actual** old counts. It cannot turn a zero count into a positive one.

## 5. A positive proportion of triples of names must carry cycles

For a fixed added column let $T$ be the original number of loose triangles. Each triangle has three distinct names. Write $a_U$ for the number giving a prescribed unordered name triple $U$. One can require
$$
                         \sum_U a_U^2=O_R(n^3).                    \tag{1}
$$
This strengthens the observation that the three-name cycle allowance can be necessary. Indeed for any sublist of $\delta n^3$ distinct old triangles the number of different name triples is then $\Omega_{R,\delta}(n^3)$ by Cauchy. The conclusion is simultaneous over all such sublists. It uses no postselection in §4.

For (1) count ordered pairs of triangles. Disjoint pairs number $O(n^6)$, pairs with one common entry $O(n^4)$, and pairs with two common entries $O(n^3)$ since any two entries have only boundedly many completions to a loose triangle. Three common entries give identical triangles. For respectively $0,1,2$ common entries the probability of equal unordered name triples with distinct names in each is $O(J^{-3}),O(J^{-2}),O(J^{-1})$ in the product law, by matching the remaining positions. Apply tag resampling (3) to this test on at most six variables. Summation gives the desired bound in expectation and Markov allows it together with all previous properties. More precisely the expected off-diagonal count is
$$
                O(T^2/J^3+Tn/J^2+T/J).
$$
Hence at any fixed requested loss $\epsilon>0$ the order ratio can be chosen so that at least $(1-\epsilon)T$ old triangles are alone on their name triple, in every new column. Here $T\le n^3$ and the constant in the probability estimate is independent of the order ratio. None of these estimates requires the triangles on a name triple to intersect. In fact distinct such triangles necessarily lie in separate components by [tag triples](tag-triples.md).
