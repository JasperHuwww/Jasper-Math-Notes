# Group presentations at arbitrary extremal density

[PROOF, provisional hand proof] Use [extremal names](extremal-names.md) with any fixed positive weights. Assume $d>0$ and take an extremal sequence there. In the nonabelian statements we use the distinct-name exclusion of [bounded kernel (1)](bounded-kernel.md), with its stated inputs. The abelian statements only need [sparse addition](sparse-addition.md) with its removal input.

## 1. Group names in a varying target

Suppose $a_x b_y=c_z$ on all but $o(n^2)$ occupied triples in an arbitrary group. The three uniform physical name laws converge in total variation to the uniform laws on
$$
                      a_0 L,\qquad L b_0,\qquad a_0 L b_0              \tag{1}
$$
for some finite subgroup $L$ of order $o(n)$ and two elements of the original group, all allowed to vary. Also every pair of names on actual entries is asymptotically uniform on the corresponding pair of cosets in total variation.

Indeed the successes give partial Latin predictions. The tight branch in [extremal names §5](extremal-names.md) would give a positive-density free subtable of a group table on three lists of distinct names. In the abelian case the opposite-diagonal addition count gives a contradiction after removing repetitions. In the general case use [rounded directions (1)](rounded-directions.md) and bounded kernel with error zero in the discrete metric, in the order row, label, column. A nontrivial matched rectangle there is an actual witness. This step for exact names does not need the intermediate octahedral inverse.

In the diverging branch, §4 there gives almost complete multiplication on three lists of distinct names of sizes $(1+o(1))m$ with $m=o(n)$. The proof of [exact names §1](exact-names.md) from these lists applies verbatim. In brief, for lists $A,B,C$ retain $A_0$ of size $(1-o(1))m$ with $|aB\triangle C|=o(m)$ uniformly. Each element of $(A_0 A_0^{-1})^4$ moves $C$ by $o(m)$, whence this fourth power has size at most $(1+o(1))m$ by summing intersections with $C$. Thus every translate of $S=A_0 A_0^{-1}$ by an element of $S^3$ intersects $S$, so $S^2=S^3$ is a subgroup. For $a_0\in A_0$ use $L=a_0^{-1}S^2 a_0$ and take $b_0$ with almost all of $A_0 b_0$ in $C$. This gives the three lists up to $o(m)$ names. Apply [(5) of extremal names](extremal-names.md) for the asserted laws.

If all degrees exceed $\kappa n$ with $\kappa>0$ fixed and each vertex has $o(n)$ errors uniformly, every name lies in the prescribed coset. At that vertex use one correct entry with both other names typical, by the physical matching. In a torsion-free target all three cosets are singletons.

## 2. A simultaneous conclusion

On the core of [extremal names §2](extremal-names.md), take arbitrary pins $p,q$ in the first two parts. With no requirement that they meet, put
$$
 U=\langle A_x,B_y,C_z\mid A_p=B_q=1,\quad A_xB_y=C_z
                           \text{ for each surviving triple}\rangle.
$$
Apply (1) inside this very group. The two pins put the identity in the first two cosets, and every generator lies in $L$, so $U=L$. In particular $|U|=o(n)$, all three vertex laws and all three entry-pair laws are asymptotically uniform on $U$ and $U^2$, respectively. For any exact solution normalize by $a_p^{-1}$ on the left and $b_q^{-1}$ on the right, and factor through $U$ by its presentation. This works even for an infinite ambient target. All errors are uniform in the pins by choosing a worst sequence.

Using the abelian argument directly in the pinned abelian presentation, the integer columns $e_x+e_y-e_z$ together with $e_p,e_q$ have full rational rank and index $o(n)$. Their codimension over $\mathbb F_\ell$ is at most $\log_\ell$ of this index. Without the pins the codimension increases by two by the two constant shifts. These conclusions also hold after **any** $o(n^2)$ further entry deletions that preserve a fixed positive linear degree floor. If needed, extract a fresh core after such deletions. The resulting group can depend on the deletions.

## 3. Uniform control of large individual fibres

Work with exact predictions on the core, even outside the group setting, on the diverging branch. Let $m$ be the common reciprocal mass in [extremal names §4](extremal-names.md). For every class on axis $i$ we have
$$
              \frac{|X_{\rm class}|}{|i|/m}\le
                         s_i^{-1/\lambda_i}+o(1).                   \tag{2}
$$
Use the core sizes and count in this formula. For example take a first class of size $\alpha a/m$. Each vertex has at least $(s_X-o(1))M/a$ entries with both other names typical. There are at most $(1+o(1))m$ typical partner pairs by the name matching. On each, the physical subproblem has volume at most $(1+o(1))\alpha^{s_X} V/m^2$ and maximum side diverging via the other parts. Sum the tail bound (1) there to obtain $(s_X-o(1))\alpha\le(1+o(1))\alpha^{s_X}$. The comparison is relative even for a single exceptional class. The same proof allows $o(n)$ errors at each vertex.

For equal weights this upper factor is $27/8$. No lower bound for the smallest class is inferred. In particular these results allow a trivial group and do not produce a nontrivial quotient.
