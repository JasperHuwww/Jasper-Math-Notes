# Queries at loose triangles in a dense mark

[PROOF, provisional hand proof] The centre can itself be a loose triangle. Three of the four possible endpoint tests per probe permit logarithmic length as in [joint shattering](joint-shattering.md). Four endpoint tests work at every fixed length via [moving glue §1](ramsey/moving-glue.md). The latter use requires conditioning on a single input before applying the two-input statement.

## 1. Statements

Use a partial Latin table $E$ with $N=o(n^3)$ four-sets on at most seven points, and any $A\subseteq E$ of size at least $\alpha n^2$. Take
$$
          D_0=(n^2+4N)/n^3,\qquad L=D_0^{-1/6}.
$$
A centre is an ordered loose triangle of $A$ written
$$
         (x,y,c),\qquad (x,j,t),\qquad (r,y,t).                  \tag{1}
$$
Within each part the two displayed vertices are distinct. Its three outer pairs $(r,j),(r,c),(j,c)$ are required absent in $E$. For probes $b\in Z$ the four test vertices are $x,r,y,j$. Each answer must be a marked pair at that vertex and $b$ (bit one) or an actual missing pair in $E$ (bit zero). Use the same rule on the other two parts, where the probe looks at the four vertices outside its own part.

* For **each choice of three** of the four test vertices in each part, take a separate pool of $d=\lfloor c_\alpha\log L\rfloor$ probe points. The resulting twelve pools can be chosen so all joint words over eight states per probe occur on at least $n^3/(2\sqrt L)$ centres apiece. The four pools in a common part are disjoint. The fourth bit is not prescribed in this assertion.
* For **all four** vertices per probe and every fixed $d$ one can take one pool of size $d$ in each part. Every joint word over sixteen states per probe has $\Omega_{\alpha,d}(n^3)$ witnesses on these same pools. There are $\Omega_{\alpha,d}(n^{3d})$ ordered choices of these pools, with the same lower constant on witnesses. This gives a growing length by diagonalization, with no claimed logarithmic rate for the four-bit result.

In the first case choose $\lfloor n/L\rfloor$ centres for each word simultaneously with all centre vertices and new third vertices fresh within each part outside the repeated query vertices and their intended uses. In the fixed-length case one may choose $\Omega_{\alpha,d}(n)$ centres per word with this property. If a probe makes a triangle on any actual centre edge in (1), the three opposite pairs of the new triangle can also be required absent from $E$.

The assertion does not require the probes in different parts to form actual cells among themselves. That extra condition would constrain the sampling.

## 2. Simultaneous initialization

At a fixed marked cell, consider the three fractions of probe vertices giving two marked pairs into that cell. By [joint shattering §5.1](joint-shattering.md), at least $\alpha n^2/2$ cells have all three fractions at least $\rho>0$. Take one independent uniform point in each part. Keep cells giving all six marked pairs at these probes. In expectation at least $\rho^3\alpha n^2/2$ cells survive. Thus with positive probability the retained mark is dense.

Any dense partial Latin subtable has $\Omega(n^3)$ loose triangles. Indeed its actual cells yield edge-disjoint triangles in the three projections, so graph triangle removal gives that many graph triangles. At most $n^2$ are generating, and every other one gives (1) with distinct vertices by Latin uniqueness. The number of ordered triangles violating any of the three outer holes in $E$ is $O(N)$ since an additional cell on a pair of the private vertices yields four cells on at most seven points, with bounded multiplicity. We can drop those triangles.

Now average over the three probes. The probability that all three cells of a fixed triangle survive is the product over the three parts of the fractions of individual probes giving **all four** marked pairs. Each of the four tests appears in one of the cell requirements, possibly twice. There are at most $n^3$ ordered centres since $x,y,t$ determine the rest. Hence there are at least $\kappa n^3$ good centres on which each of these three fractions exceeds $\kappa$ for some $\kappa=\kappa(\alpha)>0$. Use them as the records in what follows. This argument makes the lower bound simultaneous across the three axes before any splitting.

## 3. Quantitative splitting when one of the four vertices may be omitted

The projection of (1) to **any three** of $x,r,y,j$ is injective. For example $r,y$ determine $t$ and $x,t$ then determine $j$. For any choice of three, either $r,y$ or $x,j$ determines $t$, and the other position of that matching follows. The cell at $x,y$ is then determined. This also holds on each other axis.

For clarity fix $S$ of size $s\ge n^3/L$ among the good centres, a probe part and three test vertices. Fix a set of allowed probes and any conditions comparing a probe to the other two test vertices. Among these tests let $p$ be the fraction meeting the conditions, and $l$ the fraction meeting the conditions with the designated remaining test a hole. Both use denominator $sn$. We have
$$
                         p\le2\sqrt l+\frac{n^3}{s}\sqrt{D_0}.     \tag{2}
$$
Group by the other two vertices, giving at most $n^2$ groups. Within a group the remaining vertex is injective, and the same set of allowed queries is used for every member. With $d$ records, $e$ allowed probes and $m$ holes there, the local bound of [joint shattering §5.2](joint-shattering.md) is $de\le\sqrt{n(n^2+4N)}+2\sqrt{ndm}$. Summing over the groups proves (2). In particular $p$ can majorize the old mass requiring a marked hit at that test.

It follows that for each of the twelve channels a positive fraction of the probes split $S$ into eight macroscopic response classes. Indeed for any set of probes use (2) to pass from the $111$ mass to a lower bound for any prescribed word by changing one bit at a time. A mass at least $a>0$ gives at least $a^2/16$ at the next step for large orders since $L^{-2}=o(1)$. If a query gives a negligible fraction in some state assign it to one such deficient state. More precisely choose a threshold smaller than the third iterate at $\kappa/16$ of $a\mapsto a^2/16$. Each of the eight bad groups then has $111$ mass below $\kappa/16$, and at least $\kappa n/2$ queries remain by §2.

Apply [joint shattering §2](joint-shattering.md) at $M=n^3$ to obtain the first assertion before discarding defects. The proof there applies at this record scale since only $c M\theta^{\sum m_i}\ge M/\sqrt L$ is used. Here and below for alphabet sizes $k\le16$ take the split multiplier $16/15$ and the earlier-length retention factor $1/64$. The weighted projection bound (1) there still holds, and $2^{1/64}(15/16)<e^{-1/32}$. Choose successive length ratios at most $\lambda/1000$ for the resulting one-channel fraction $\lambda\le1$. Require $\theta<1/16$, so the total number of words is at most $16^{\sum m_i}\le L^{1/4}$.

## 4. Four simultaneous tests at fixed length

For each fixed $a>0$, whenever $s\ge a n^3$, in any of the three four-test channels at least $\theta_a n$ probes split $S$ into all sixteen states of size at least $\theta_a s$ for some $\theta_a>0$. As in §3 it is enough to start on any set of probes giving positive all-hit mass, and change one test from a marked hit to an ambient hole preserving positive mass up to a change in the constant. We give the steps to avoid conditioning on the output.

Take the output vertex among $x,r,y,j$ and prescribe all three other tests as masks on the probe and the corresponding input vertex. Freeze one input. At a fixed frozen value the mapping from the two remaining inputs to the output, on the selected centres, is a partial Latin table. Indeed the three inputs determine everything uniquely, and replacing either unfrozen input by the output preserves this property by the three-coordinate injection. The mask at the frozen input and the allowed set of probes can be absorbed in either of the remaining two masks. Apply [moving glue §1](ramsey/moving-glue.md) on this table to the ambient shadow between output and probe. Its required count of both-positive angles is at most $4N$ away from the diagonal. A marked hit implies an ambient hit. Positive total initial mass in $n^4$ units and vanishing final mass would give a frozen value with positive initial mass and vanishing final mass in $n^3$ units, contradicting that lemma. The same argument works after any fixed permutation of the parts. Applying it up to four times proves the claimed splitting bound by assigning deficient queries as in §3.

The splitting constant above depends on the lower bound for $s/n^3$. To avoid a circular dependence between the record threshold and the length obtained, we count the fixed-size arrays directly.

Take $16^{3d}$ independent centre records and $d$ probes in each part, prescribing one different joint word to each record. First obtain a positive count for all marked hits using §2. For one centre and all the probes, the fraction with all its tests positive is at least $\kappa^{3d}$ by independence of the probes given the centre. Averaging over the probe tuple first and using Jensen gives a positive fraction for all the centres at once. Now change the required bits one at a time. Freeze every other centre and every probe except the one in this bit. The other tests involving the free probe on the other centres become a set of allowed probes. The tests on the free centre involving other probes are restrictions on that record. For its remaining three tests at this probe apply the preceding two-input argument, absorbing the restriction on the record into the partial table. A contradiction at the full denominator passes to positive-density frozen fibres because the normalized counts at every stage are bounded by one. This proves positive mass for the entire prescribed array. Given the probes the record counts multiply. All factors are at most one in $n^3$ units, so a positive fraction of probe tuples have every factor bounded below. This proves the claimed multiplicity. The fixed-size argument uses no uniform modulus for the moving glue bound.

## 5. Removing collisions and charging the opposite holes

Test entire random pools before restricting them. All pool points are distinct in each part except on an event of probability $o(1)$. For a given record, each completed pair at a fixed source determines its third vertex injectively as a function of its probe. Thus an unintended coincidence against a centre vertex, another probe or a third vertex using another probe has probability $O(1/n)$ by exposing the other probe first. For the same probe two new vertices in the same part arise from distinct sources in another common part, so cannot be equal. Summing gives $O(n^2(1+\log L)^2)$ expected defective records. The same bound applies at fixed length with a constant depending on $d$.

For a new triangle using one centre cell and two hits of one probe, a failed opposite hole gives $O(N)$ possibilities for that cell and probe by [joint shattering (2)](joint-shattering.md). A given cell occurs in at most $3n$ centres (1), since in each role specifying the other internal vertex determines the triangle. Thus the expected number of affected centres over the pools is $O((1+\log L)N)$, also $o(n^3/\sqrt L)$. Markov permits dropping all these exceptions in both assertions. For the fixed-size argument we only need to discard a vanishing fraction of the full probe tuples. The many successful tuples persist.

A given vertex in a specified centre role costs at most $n^2$ records by the parametrization by the three internal vertices and Latin uniqueness. At a fixed probe the same bound holds for a new third vertex because it determines the source vertex. A previously chosen record therefore conflicts with at most $O(n^2(1+\log L)^2)$ other records in the first assertion, or $O_d(n^2)$ in the second. In the first case $nL^{-3/4}$ records suffice and the lost mass is $o(n^3/\sqrt L)$. In the second case take a sufficiently small positive linear number per word. This proves freshness.

## 6. A remaining constraint

For example, the fixed-size assertion permits a prescribed four-bit response at a fresh letter on the two rows and two columns of (1). The three actual centre cells remain a loose triangle with empty opposite pairs. If one also required an $X$ probe, a $Y$ probe and a $Z$ probe to make a common actual cell, the initial averaging over the independent probes would no longer apply. Even the all-hit choice at these three probes would then give six occupied crosses between that cell and each centre cell. The corresponding unrestricted positive-density conclusion is not used here.

## 7. Finite checks

[DATA] [Local tests](code/check_codex_triangle_shattering.py) passed on 34 boards with 2,430 marked centres before imposing outer holes. The counts include 29,160 three-coordinate projections of records, 12,792 partial Latin fibres after freezing, 41,394 all-hit screening tests, 1,224 grouped bounds in §3 and 155,667 charges of defective opposite pairs. No asymptotic removal or compactness inference is verified by these checks.
