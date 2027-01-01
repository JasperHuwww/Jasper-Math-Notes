# Packing disjoint Pasch switches on the given points

[PROOF, provisional hand proof] Use [crossing six (1)–(2)](crossing-six.md). A switch exchanges the sets
$$
       \{e_X,e_Y,e_Z,o\}\ \longleftrightarrow\
       \{p,r_X,r_Y,r_Z\}.                                          \tag{1}
$$
They have identical projections on all pairs. We call the first side old, although $o$ is added in a hole. All vertices of (1) belong to the three original parts.

## 1. An optimal resolution by actual switches

Under the hypotheses of [crossing six §1](crossing-six.md), all but $o(n^3)$ false triangles can be partitioned into $(3\delta^2+o(1))n$ classes, each of size $(|M|-o(n^2))/3$, such that the switches within one class are disjoint on all pair positions. In particular for each class $I$ there is an extension $M\cup O$ of $M$ by $|I|$ entries. Switch every designated Pasch in this extension. The result $L$ has the same three projections as $M\cup O$ and, at all three pivots, satisfies for every partial subtable and all unit-bounded complex inputs
$$
       \mathbb E_s b(g\overline{f_s})
        \le \left(\frac{4}{3\delta^2}\right)^4\min(b(f),b(g))+o(1). \tag{2}
$$
Here $b$ and the matching move are as in [crossing integrals §4](crossing-integrals.md). Errors are uniform in the retained class. The same holds for any choice of one, two or three of the four new roles with 4 in (2) replaced by their number and with arbitrary sublists of those roles. Unchanged old entries may be included in all these estimates. In particular the switched extension has hereditary (H). The number of classes is best possible to leading order since each switch uses three distinct actual entries.

Use the global vertices from [crossing six §2](crossing-six.md) with $J=\lceil 3\delta^2 n\rceil$ indices. Locally merge the three positive site families into one copy of **actual entries**. On a record take vertices $e_X,e_Y,e_Z$ in this one family, together with the three separate negative sites $ab,ac,bc$. These capacities suffice. Two records meeting in an occupied pair on the old side would share its unique actual entry, and the negative sites cannot meet occupied pairs. Give weight $1/J$ per edge. The load at an actual entry is the sum of the three old positive site multiplicities divided by $J$, hence $1+o_{L^1}(1)$ over entries. The negative loads are at most $1/3+o_{L^1}(1)$ in the sense of summed excess. Pair loads remain $o(1)$ by summing over the at most nine assignments to old roles. Trim and round as before. Discard $o(n)$ bad indices using the same simultaneous tests. In the analogue of [crossing six (5)](crossing-six.md) the reference multiplier is now $1/(3\delta^2)$.

The four new roles on the right of (1) are injective images of the record, so the reference cap for their sum is $4/(3\delta^2)$. Their union is already Latin since all switches are disjoint on pairs. Apply [crossing integrals §§1–4](crossing-integrals.md). The $o(n^2)$ unchanged old entries cost $o(1)$, by the one-endpoint bounds or the probability of hitting one in a fixed number of slots. No bound on a reference for $O$ is needed.

## 2. A restriction on what this proves

Every occupied witness in $L$ could see switched entries. Even on the prescribed old side each designated Pasch contains a hole of $M$. A marked count in the new table has not been transferred to the original entries. In particular the $|I|$ designated witnesses on each side alone are of quadratic order, whereas (2) is a test at cubic scale.
