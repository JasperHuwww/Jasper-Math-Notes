# Bounded comparisons through a Latin substitution

[PROOF, provisional hand proof] The one-slot tests of [crossing integrals](crossing-integrals.md) give a composable version of a linear (H) bound. This suffices even for an arbitrary choice of inner table over each occupied outer cell. We make no tensorization claim for (H) alone.

## 1. The input property

At a specified pivot, call a family of nonnegative slot measures $\mu(x,y,s)$ admissible with bound $C\ge1$ if each has both single-endpoint averages at most $C$ and the following joint approximation holds along the sequence. Choose once for each member and each $0\le w\le\mu$ a kernel $0\le K_{\mu,w}\le C$. In (1) of [crossing integrals §1](crossing-integrals.md), with each slot filled by any such subdensity of any member, replacing **all** slots by their chosen kernels costs $o(1)$, uniformly over the choices. The pivot is shared, the other variables are integrated independently, and bounded unary factors on each variable and binary factors between endpoints of distinct slots are arbitrary. Slot counts, factor counts and bounds are any fixed constants. One can use the same rule for increasingly many fixed parameters by slow diagonalization. The family may include the constant density one with its subdensities unchanged. We do not require approximation against arbitrary singular companions outside the family.

Both the two-sided catalogue comparison with bounded reference and its [nonnegative upper version](crossing-schedules.md) give this property by choosing a comparison separately for each subdensity against their common lists and telescoping. It passes to arbitrary restrictions. For sums of boundedly many measures split the subdensity between the measures, approximate separately and sum the results. For linear (H) one applies the joint property in four slots, then uses [crossing integrals §4](crossing-integrals.md). For a partial Latin table the slot measure is $n$ times its triple indicator, in the chosen orientation.

## 2. Arbitrary inner choice over the outer triple

Suppose the outer measures $\mu$ on three $n$-sets form an admissible family with bound $C$ and the inner measures $\rho_e$ on three $m$-sets, indexed by $e=(x,y,s)$, all belong to a second admissible family with bound $D$. Assume $n,m\to\infty$ in any relative sizes. Then
$$
      \lambda((x,x'),(y,y'),(s,s'))=
                  \mu(x,y,s)\rho_{(x,y,s)}(x',y',s')               \tag{1}
$$
ranges over an admissible family with bound $CD$. The inner objects need not be isomorphic or independent. If the property holds in every orientation of each constituent, it does so on (1). Substituting partial Latin tables in a partial Latin table always gives a partial Latin table by first using uniqueness in the outer coordinates.

To prove this, the endpoint bounds multiply by iterated averaging. For any $0\le w\le\lambda$ choose $v_e\le\rho_e$ with $w(e,e')=\mu(e)v_e(e')$, putting $v_e=0$ at empty slots. Choose inner comparisons $k_e$ for $v_e$. First replace $w$ by
$$
                          \mu(e) k_e(e').                          \tag{2}
$$
Make this change simultaneously in every slot. Indeed fix the outer variables and pull out all the $\mu$ factors. The remaining integrand is an inner joint test, even when the choice of the inner measures varies arbitrarily with all three coordinates of their respective outer triples. The uniform $o(1)$ cost integrates to $o(1)$, since the nonnegative outer product has integral at most $C^h$ for $h$ slots by conditioning on the outer pivot.

Now fix the inner variables. The function in (2) divided by $D$ is a subdensity of $\mu$. Use its chosen outer comparison and multiply back by $D$. This defines the final kernel pointwise in $e'$ using the entire outer slice at $e'$. It is a function of the single product slot, with no dependence on the other slots or their tests. The outer joint estimate costs at most $D^h o(1)$ before averaging the inner variables. The allowable binary factors remain allowable in both operations because their endpoint slots differ. This proves the claim.

## 3. Stability and interpretation

The assertion iterates at any fixed depth, with the product of the bounds. In particular direct products of a fixed number of the tables constructed by [crossing groups](crossing-groups.md) at nonidentity shifts have a linear hereditary (H) estimate. The inner choice in (1) may be different at each outer entry, with no regularity as a function of the outer variables. For the estimate at a second orientation, interchange the two sets of variables throughout, grouping the corresponding outer and inner vertex types together as for the original orientation.

For partial Latin tables the property is also insensitive to $o(n^2)$ entry changes per table, uniformly over a family. Delete the exceptional entries from each test subdensity and use the original comparison. In a joint test the cost for that slot is $o(1)$ times a fixed constant by conditioning on the label and bounding all the other slot masses. This also applies to a bounded union with total endpoint averages bounded by a constant. For clarity the endpoint bound in the definition may always be increased to cover the new family.

There is an important distinction in the use of (1). When fixing the outer variables, an arbitrary unrelated partial Latin companion on the product need not induce an inner slot with bounded endpoint averages. For example its outer partner may depend on the inner row, and conditioning on that partner may thin the available rows to a very small set with large conditional density. The simultaneous inner replacement used here always starts with subdensities of the stipulated substitution family.

## 4. A quantitative restriction on projection to a sparse-count table

Assume a partial Latin table $T$ of order $N$ has the property of §1 at pivot $Z$ with bound $C$. For **any** mark $A$ of mass $\alpha=|A|/N^2$, put $p=1_{\operatorname{proj}_{XY} A}$. Let $Q(A)$ include repeated arms. Then
$$
     Q(A)/N^3\ \ge\ C^{-2}\alpha^6-o(1).                          \tag{3}
$$
In fact let $K$ compare $N1_A$. From the one-slot tests $\mathbb E K=\alpha+o(1)$ and $p$ has normalized cut distance $o(1)$ from $\bar K=\mathbb E_s K$. Use the two-slot comparison with the actual crosses $p(x,v),p(u,y)$ and then replace these by $\bar K$. At each replacement, fixing the other arm endpoints and pivot leaves separate bounded weights on the two arguments of the replaced cross. This gives
$$
       Q(A)/N^3=\mathbb E K(x,y,s)K(u,v,s)\bar K(x,v)\bar K(u,y)+o(1).
$$
Apply [independent profiles (2)](independent-profiles.md) to $K/C$ and rescale by $C^4$. No vertex or shadow discrepancy of $T$ was used.

Now take arbitrary maps of the three vertex sets to those of a partial Latin table $M$ of order $n$. Let $A$ consist of entries mapping into $M$. Write $\lambda_x,\mu_y,\rho_s$ for the three pushforwards of the uniform vertex measures. At the $Z$ pivot write $D_s$ for the rows at $s$ in $M$, $I_s$ for the columns, and $\mathcal B_s$ for the ordered successful pairs of **distinct** rows there. Then
$$
 \frac{\alpha^6}{C^2}\le
 \alpha\min(\|\lambda\|_\infty,\|\mu\|_\infty)
    +\sum_s\rho_s\sum_{(x,u)\in\mathcal B_s}
                 \lambda_x\lambda_u+o(1).                         \tag{4}
$$
Indeed any successful marked description projects to a successful description in $M$ with repetitions allowed. Repetition there forces the two rows to have equal names and the two columns to have equal names. After choosing a first marked arm the second row has at most the corresponding row fibre size as options, and likewise for the column by injectivity at the pivot. For nonrepetitions just sample the projected label and two row names, dropping all remaining conditions. One can instead use column weights in the second term with the corresponding ordered successful column pairs.

At $Q_Z^\circ(M)=0$, a single diffuse endpoint map forces vanishing incidence regardless of both other maps. The same holds at $Q_Z^\circ(M)=o(n^3)$ with row and label fibres of mass $O(1/n)$, without a column constraint. The error in (4) is uniform in the target and maps, but no rate is provided.
