# Forty-eight colours with all selected slots and no private data

[Proof modulo finite vector Ramsey, arithmetic removal and Kneser's theorem, provisional, priority independent review]

## 1. Statement

Use [slot palettes §1](slot-palettes.md), with arbitrary finite abelian groups $G$ varying along the sequence. Take a singleton private alphabet at every base point. Thus a point is a vector of $M-1$ slots, and $b=|G|^{M-1}$. On each binary projective line there is a selected Latin completion using the two slots at each point addressed by the other points on that line. External indices obey the sum rule with arbitrary selected-profile offsets. A colour is an arbitrary function of the selected profile, with a different function allowed on each line. It can equivalently be computed from the four selected slots at **any** two points on the line.

For at most 48 colours there are $\Omega(M^3b^3)$ monochromatic four-sets on at most seven actual points. This is a uniform statement as $M=2^k-1$ tends to infinity. In particular it allows unbounded slot alphabets and nonlinear selected tables. The binary 16-colouring of [Steiner stars §§7–8](steiner-stars.md) has nontrivial private data and is outside this assertion.

## 2. Passing to homogeneous supports

Suppose the normalized count tends to zero. On each line record a most frequent colour $c$, of probability at least $1/48$, breaking ties by a fixed rule. For this colour record rounded measures of

* the six directed supports $S_{x,h}$ of raw values $Y_x(h)$ at which the conditional colour frequency is at least $\theta_S$,
* the three supports $T_{x,y}$ of the differences $Y_x(h)-Y_y(h)$ at the pair opposite $h$, at cutoff $\theta_T$,
* the three joint probabilities that the two raw letters towards the third position lie in their respective directed supports and their difference lies in the difference support.

Use positions in the reduced row order of [slot palettes §2](slot-palettes.md). The supports of the first type are defined under the uniform block law. They are the same whichever input pair is used, by the Latin property. Reversing an input order negates its difference support.

For every fixed pair of cutoffs and rounding mesh, pass to a homogeneous nine-space $W$ with vanishing probabilities for all prescribed sail and matched angle tests, as in [four lift spectrum §1](four-lift-spectrum.md). Let $\theta_T$ and the mesh go to zero and take $\theta_S=\theta_T^2$. Make a diagonal choice with all test probabilities $o(\theta_S^3)$, and sufficiently small at each fixed pair of cutoffs for the removal losses below to be $o(\theta_T)$ in normalized measure. Pass to limits for all recorded measures. Thus each directed role has one limiting size across all lines. Only measures, not the sets or completions, are assumed common.

Choose, independently on every line of $W$, one selected profile conditional on colour $c$. Write $\beta_B(h)$ for the offset at an external $h$. We can fix these choices simultaneously with two properties.

1. For every $h$ and line $B$ avoiding it the number of triples $y_p\in S_{p,h}$, $p\in B$, with $\sum_{p\in B}y_p=\beta_B(h)$ is $o(|G|^2)$. Indeed the uniform external slots obey just this sum. Given them the three other raw inputs at each spoke are independent uniform across all three spokes, by [private slots §3](private-slots.md). Their success probability on heavy values is at least $\theta_S^3$.
2. On each triangle of lifts over a quotient line through the projection modulo $h$, the three signed translated difference supports of [four lift spectrum (1)–(2)](four-lift-spectrum.md) have pairwise intersection measures $o(1)$. The two incident profiles in an angle are independent because they use disjoint slots at the common point and there are no private data. Use the raw-pair angle bound of [private slots §4](private-slots.md) with cost $\theta_T^2$.

In both assertions conditioning on colours costs bounded factors. The expected sum of the finitely many nonnegative errors tends to zero, which justifies the common choice. By [arithmetic removal for finite abelian groups](https://arxiv.org/abs/1106.4243), applied to the row $(1,1,1)$ of determinantal one and translating the target if necessary, trim $o(\theta_T|G|)$ elements from each directed support to make property 1 exact. Take the union of deletions over the fixed finite list. For groups of bounded order the errors are eventually zero without removal. Keep the difference supports unchanged. All ensuing counts ignore losses of $o(1)$ in normalized measure.

## 3. Bounds at one target role

Fix a target role and take $h$ in this role throughout its spokes, by the reduced basis construction. There is a linear section of the quotient for which on every spoke the unflipped leaf has the same role. If $h$ is the first reduced row, omit this row in the section, so the representative is in role 2. If $h$ is last, omit that row and the representative is in role 1. If $h$ is the sum of all rows, omit the first row. The representative has later pivot than $h$ and is in role 2.

Denote the trimmed supports towards $h$ on the unflipped and flipped leaves by $A_i,B_i$ for nonzero quotient directions $i$, and their limiting measures by $a,b'$. Write $t$ for the limiting difference support measure and $T_i$ for its actual set in unflipped minus flipped order. Let
$$
      D=\lim_{k\to\infty}\max_{i\ne0}
      \Pr_{u,v\in G}\{u\in A_i,\ v\in B_i,\ u-v\in T_i\},
$$
along the chosen sequence. The rounding of joint probabilities and vanishing trimming losses ensure this common limit applies to every line in every direction for this target role.

The four lifts on any quotient line $\{i,j,k\}$ give four forbidden sums
$$
           A_i+A_j+A_k,\qquad A_i+B_j+B_k
                      \quad\text{and its permutations}.          \tag{1}
$$
Each sum misses its corresponding offset. All supports have positive limiting measure at least $1/48$. Two sets in a forbidden sum have total measure at most one by translation. Consequently $a,b'\le1/2$. By property 2 and the three unflipped difference supports translated in [four lift spectrum (1)](four-lift-spectrum.md), $t\le1/3$. Independence of either letter and the difference gives
$$
                         D\le\min(a,b')t .                       \tag{2}
$$

We prove the strict inequality
$$
                             a b' D < 1/48 .                     \tag{3}
$$
If $a+b'\le0.79$, the left side is at most $(0.395)^3/3<1/48$. Hence assume $a+b'>0.79$. Both sizes exceed $0.29$.

## 4. Small indices forced by a missing sum

For three sets $X,Y,Z$ with a missing sum let $H$ be the stabilizer of $X+Y+Z$, $q=[G:H]$ and $r_X,r_Y,r_Z$ the numbers of occupied cosets. The sum in $G/H$ has trivial stabilizer and so does each two-set partial sum. Two applications of [Kneser's addition theorem](https://arxiv.org/abs/1303.3539) give
$$
                 r_X+r_Y+r_Z\le q+1,\qquad q\ge2.                 \tag{4}
$$
If the three limiting measures sum to more than $7/6$, then $q\le5$ eventually. If all exceed $0.29$ and at least two exceed $0.395$, indices three and four are impossible. At three two of the coset counts would be at least two, at four all three would be at least two. At index two all sets lie in single cosets. At index five all three occupy exactly two cosets.

Suppose first $b'\ge a$. Every mixed triple in (1) has sum of limiting measures $a+2b'>1.185$ and two entries above $0.395$. It has one of the two indicated structures. Any two such triples containing the same **flipped** support have the same subgroup. Indeed two different index-two subgroups give an intersection of their cosets of measure at most $1/4$. For two different index-five subgroups two pairs of cosets intersect in measure at most $4/25$. Across indices two and five the intersection has measure at most $1/5$. These bounds follow from surjectivity onto the product of the prime-order quotients for distinct kernels. All are smaller than the support size. Any two flipped supports occur together in a mixed triple. Thus the subgroup is common to all directions, and the same assertion about coset counts holds for the unflipped supports.

If $a>b'$, apply the argument first to the all-unflipped triples with $3a>1.185$. Any two unflipped supports occur together, so again there is one subgroup. Pass to a subsequence of constant index as needed. For index five we have $a\le0.4$, hence $b'>0.39$ and $a+2b'>1.18$. For the mixed triples (4) still excludes three and four since all sizes exceed $0.39$. The common unflipped support forces index five with the same subgroup. For index two each $B_j$ lies in one coset of the same $H$. Indeed if $B_k$ met both cosets, the forbidden sum $A_i+B_j+B_k$ would force $B_j$ to avoid two translates of $-A_i$, one per coset, so $b'\le1-2a<0.21$ in the limit. This contradicts $b'>0.29$.

The two alternatives apply along all further subsequences used to compute $D$. In particular the subgroup may vary with the ambient group.

## 5. The index-five and index-two bounds

At index five both sizes are at most $2/5$. Among differences between two two-element sets in the quotient of order five, at most one residue occurs twice and the others occur at most once. Indeed two double residues would give a nontrivial translation stabilizing a two-element set. For fixed difference the possible first letters therefore have measure at most $1/5$ except on one residue of measure $1/5$, where the bound is $2/5$. It follows that
$$
       D\le t/5+1/25\le 8/75,\qquad
       a b'D\le(2/5)^2(8/75)<1/48 .
$$

At index two translate the individual slots at $h$ by subtracting a representative of their respective support cosets. Translate the differences and the offsets accordingly. Every sum of the three trimmed sets in (1) now equals $H$ since even two have total measure greater than $1/2$ inside that coset, measured with the original denominator. Thus every adjusted offset is in the *other* coset. Subtract the same element outside $H$ from all adjusted offsets. They are now in $H$. These changes preserve all signed intersection measures. On a side between two lifts the common pivot cancels, and the two leaf translations give precisely the signed changes of the two cross differences. The last common offset change translates both compared sets equally.

Intersect every adjusted difference support with $H$ and measure these new sets with denominator $|H|$. The probability of colour $c$ with either letter outside its trimmed coset is at most $2\theta_S+o(\theta_T)$. Since each heavy difference has conditional colour probability at least $\theta_T$, the measure of the difference support outside the prescribed coset is at most $(2\theta_S+o(\theta_T))/\theta_T=o(1)$ in the original denominator. Hence the new measures all tend to $2t$.

The four triangle intersection bounds persist inside $H$ with at most a factor two. Thus $2t\le1/3$, and equality is impossible by [four lift spectrum §§3–6](four-lift-spectrum.md) applied to $H$. Here the offsets are fixed, so the concentration step of §3 is automatic. In detail the three indicators on each triangle would sum to one up to vanishing $L^2$ error. For any significant character in the normalized Parseval selection all four signed equations use the same fixed phases, which forces degenerate magnitudes. The common triple and third-moment contradiction are unchanged. Consequently $t<1/6$ in the index-two case. Then (2) gives $a b'D\le t/8<1/48$. This proves (3).

## 6. Combining the three roles

Use subscripts $h$ now for target **roles**, and $s_{x,h}$ for the limiting size of the support from role $x$ to role $h$. Thus $a_h b'_h=s_{x,h}s_{y,h}$ where $x,y$ are the remaining roles. On any line with input pair $x,y$, the four raw selected letters are independent uniform. For colour $c$ the two directed letters towards each other must lie in their supports, and the two letters towards $h$ must satisfy the event defining $D_h$, up to vanishing error. The common joint probabilities recorded in §2 allow all three bounds on the same line, although the three target-role arguments may use different choices of the actual centre.

Taking a limit $p$ of the common colour frequency on any one sequence of lines gives
$$
       p\le s_{x,y}s_{y,x}D_h,\qquad
       (1/48)^3\le p^3\le\prod_{h=1}^3(a_h b'_h D_h)<(1/48)^3 .
$$
Each of the six directed factors occurs exactly once after multiplication. This contradiction proves the assertion.

The proof uses the same colour on all the lines and upper bounds on a single colour frequency. It does not claim that 48 is the optimal threshold. In particular the gap between the raw-slot estimate and the host with arbitrary private data has not been closed.

## 7. A sharp bound for fixed alphabets and for bounded lists of difference supports

[Proof, provisional, priority independent review]

If $|G|\le g$ for a fixed integer $g$, **63 colours** force $\Omega_g(M^3b^3)$ witnesses in §1. More generally, suppose that for each fixed difference cutoff $\theta_T>0$ the difference supports on all lines in each ordered role and colour can, to arbitrary fixed accuracy $\epsilon>0$ in normalized symmetric difference, be covered by boundedly many sets up to translation. The bound can depend on $\theta_T,\epsilon$ but is uniform in the system. Then the same statement holds, with the constant allowed to depend on this covering bound. This is automatic for bounded alphabet and also for some growing alphabets. The covering assumption is only needed for arbitrarily small cutoffs.

Use §2 with 63 in place of 48, and include the index of the approximating set for each pair in the record. Use accuracy tending to zero, fixed before choosing the Ramsey dimension at each stage. For a fixed target role the linear section in §3 ensures that the orders on the spokes agree in role notation. Thus the supports $T_i$ are translates of one set $T$ up to vanishing errors. If $T_i$ is close to $T+d_i$, replace the raw letter at the unflipped leaf by itself minus $d_i$ and subtract the corresponding shifts from all offsets. The support at this leaf is translated accordingly. All four signed intersection tests are unchanged by this change of origin, as in §5. We may therefore use a single $T$ in these tests up to errors $o(1)$.

Fix any quotient line and denote its four adjusted offsets by $\beta_0,\beta_i,\beta_j,\beta_k$. The four sets
$$
          T+\beta_i,\qquad T+\beta_j,\qquad T+\beta_k,\qquad
                              -T+\beta_0                         \tag{5}
$$
have pairwise intersection measures $o(1)$. For the first three use the triangle omitting lift zero. Reversing the sign of a translation difference preserves the autocorrelation of a single set. For the pair indexed by $j$ and zero use the two sets $T-\beta_0,-T-\beta_j$ in the triangle omitting $i$. Translating both by $\beta_0+\beta_j$ gives exactly the desired pair. This works for each $j$. Thus $t\le1/4$.

The small-index argument of §4 only used positivity of all six support sizes and remains valid. At index two, after the above change of origin each oriented difference support lies, up to $o(1)$, in a coset of the same $H$. Since all approximate $T$ and $t$ is positive, these cosets are identical. In translating the directed supports into $H$, one may thus choose representatives whose **difference is fixed across all spokes**. Choose any representative at the flipped leaf and add a fixed representative of this difference coset to obtain the one at the unflipped leaf. The adjusted difference supports remain close to the same set. As in §5 put all offsets in $H$ and intersect the common set with $H$ after these translations. Applying (5) with denominator $|H|$ gives $t\le1/8$ in the original group.

Now the three cases of (3) have respective bounds
$$
       (0.395)^3/4 < 1/64,\qquad
       (2/5)^2(1/20+1/25)<1/64,\qquad
       (1/2)^3/8=1/64.
$$
Thus the product over targets gives $p\le1/64$, impossible for $p\ge1/63$. This proof for bounded alphabets requires neither the spectral limiting argument nor arithmetic removal. In that case the full supports can be recorded and a positive error is bounded away from zero at fixed cutoffs.

## 8. Synchronized private data

[Proof] Both §1 and §7 extend to an arbitrary private alphabet under the following additional hypothesis. There is a random assignment $p\mapsto P_p$ of private data to all base points. The data are independent uniform on every three linearly independent base vectors. On every base line and for every sampled assignment, completing any two chosen private inputs with **arbitrary** selected slots gives exactly the prescribed private output. The colour can use the entire selected profile including all private data. For §7 the bounded-list condition, if needed, is on the induced slot-only systems and uniform across the assignments. For example, take any common binary vector space of private data and complete them additively, using a uniform random linear map from the base. Its target dimension is unrestricted.

Indeed fix the assignment. The selected and external tables restricted to it have the required Latin property. The proofs above count witnesses obtained by one of a bounded list of ordered tests per projected three-space. In each test three linearly independent base points supply the inputs. For a sail these are the centre and two hits. For a matched angle they are the pivot and one other point from each lift. Thus upon averaging the assigned private data and sampling the free slots independently, we have exactly the uniform original input law for each test. The uniform lower bound for successful ordered tests survives averaging and gives the result by bounded multiplicity. There is no need for the assignment to be independent of which tests succeed.

## 9. A 64-colour construction

[Proof] The bound in §7 is best possible already over $G=\mathbb F_2^3$. Write
$$
            Y_p(w)=(A_p(p+w),L_p(w))\in\mathbb F_2^2\times\mathbb F_2.
$$
On a line let the two-bit sum $A_x(y)+A_y(x)=t$ be common to all three pairs. Require the three two-bit rows of selected $L$ entries, each in increasing address order, to sum to zero. Write $\ell$ for the rows at the first two points in increasing order. The colour is $(t,\ell)$, with 64 possibilities. This is exactly the selected part of [Steiner stars §2](steiner-stars.md) without the potential or padding coordinates. Any two points determine $t,\ell$ and then both selected slots at the third. For an external index $h$ impose
$$
       \sum_{p\in B}Y_p(h)=
          \left(b_B(h),\,1+\sum_{p\in B} f_{\ell}(p,h)\right),
$$
where $b_B(h)$ takes four distinct two-bit values on the four lifts of each quotient plane, and $f_{\ell}(p,h)$ is the value of $L_p(h)$ prescribed by $\ell$ on the line through $p,h$ in the ordering of that line. This uses every external slot exactly once and gives unique completion.

The last bit forbids a monochromatic sail. For an angle over two different lines, either cross matching has common base sum $h$ outside the two lines, and the two lines are different lifts of the same quotient plane. Adding their first two offset bits contradicts monochromaticity of the two crosses, since their two observed sums $t$ would cancel. The exhaustion in [Steiner stars §§1,5](steiner-stars.md) leaves only $O(M^2b^3)$ monochromatic four-sets, or a vanishing fraction of the cubic scale.

To obtain full systems one may add one private bit completed additively, which is covered by §8. The new fibre size is $b=2^{3(M-1)+1}$. Its exponent is odd, so $b+1\equiv3\bmod 6$. Add one common point and put a Steiner triple system on each enlarged fibre as in Steiner stars §1. The internal blocks add at most $O(M^2 b^3)$ witnesses. This gives a sharp threshold within this specified class even for completions, with no bound of 63 for general full systems.

## 10. Checks and another sufficient hypothesis

[Finite checker](check_raw_slot_count.py) verifies the scalar branches with rational arithmetic, the 100 index-five difference comparisons, 19,051 cyclic support pairs of orders 2 through 12 modulo separate translations meeting the specified missing-sum tests, 565,296 signed four-copy comparisons and 37,800 comparisons under changes of origin. For §9 it checks 172,032 ordered input projections and their colour frequencies, 7,168 sail tests and 4,128,768 paired cross tests in the Fano base. These computations check finite components only.

[Shared frequencies](shared-frequencies.md) gives another sufficient condition for §7, in terms of uniform $L^2$ approximation by bounded Fourier lists which may use completely different characters on different lines.
