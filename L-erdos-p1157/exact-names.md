# The group presented by a saturated table

[PROOF, provisional hand proof] Use the hypotheses on density and counts in [saturated names §1](saturated-names.md). We give a sharper account of the exact case. The normalization in §2 removes both free choices of origin.

## 1. Actual cosets in the original group

Suppose $a_x b_y=c_z$ on all but $o(n^2)$ occupied triples, in any group, given the discrete metric. There are a finite subgroup $H$ and elements $a_0,b_0$ such that the three name laws are within total variation $o(1)$ of uniform on
$$
                          H a_0,\quad a_0^{-1}H a_0 b_0,\quad H a_0 b_0
                                                                  \tag{1}
$$
respectively, with $|H|=o(n)$. Equivalently, set $L=a_0^{-1}Ha_0$ to write the three cosets as $a_0 L,L b_0,a_0 L b_0$.

Indeed [saturated names §2](saturated-names.md) gives sets $A,B,C$ of distinct names of sizes $(1+o(1))m$ with $m=o(n)$, near-uniform vertex laws on these sets and $ab\in C$ for almost every $a,b$ there. Retain the $(1-o(1))$ fraction $A_0$ with $|aB\triangle C|=o(m)$ uniformly. For $S=A_0 A_0^{-1}$ we have $|sC\triangle C|=o(m)$ uniformly in $s\in S$, hence also for every $s\in S^2$. Since $\sum_g |g C\cap C|=|C|^2$, we have $|S^2|\le(1+o(1))m$. For any $g\in S^2$, both $gS$ and $S$ are contained in $S^3$, whose size is at most $(1+o(1))m$ by the same estimate. In particular for $g\in S^3$, $gS$ and $S$ intersect by the estimate on $S^4$ and $|S|\ge|A_0|$. Thus $S^3\subseteq S^2$ and $H=S^2$ is a subgroup of the claimed order asymptotic to $m$.

Take $a_0\in A_0$. Then $A_0\subseteq H a_0$. For a typical $b_0\in B$, $A_0 b_0$ lies almost entirely in $C$. Thus $C$ agrees up to $o(m)$ names with $H a_0 b_0$. Use $a_0 B$ to get the description of $B$. The physical probability conclusions follow by §2 there.

If the equation holds exactly and every vertex has degree at least $\kappa n$ for fixed $\kappa>0$, then **every** name is in its indicated coset. Each vertex is incident to an entry having both other names in their cosets, since the total exceptional vertices on the other parts are $o(n)$ and each costs at most one incident entry. Now solve for the remaining name. The same applies with $o(n)$ defects at each vertex.

## 2. A finite universal group

At the half cap remove vertices of degree below $n/3$ simultaneously, then equalize the part sizes by arbitrary further deletions down to the smallest size. This costs $o(n)$ vertices per part by the degree cuts. Each remaining degree is at least $n/4$ for large orders. Work on this core $T_0$, keeping $n$ as the asymptotically equivalent size. Fix any row $p$ and column $q$ of the core. They need not meet. Take the abstract group
$$
      U=\langle A_x,B_y,C_z\mid
        A_p=B_q=1,\quad A_x B_y=C_z\ ((x,y,z)\in T_0)\rangle .   \tag{2}
$$
This is the free group on these symbols divided by the normal closure of the relators. Apply §1 to the actual maps into $U$. In the second convention of (1), the first two cosets contain the identity. Thus all three cosets equal $L$, and all the generators are in $L$. It follows that
$$
            |U|=o(n),\qquad
            \max_{D=A,B,C}d_{\rm TV}(\mathcal L(D),{\rm Unif}(U))=o(1).
                                                                  \tag{3}
$$
In particular the presented group is **finite** for all sufficiently late boards. This argument does not assume residual finiteness. Without the two normalizations in (2), even the table of order one would have a free choice of both inputs.

Every exact group chart of this core in any target group $G$ is of the form
$$
          a_x=a_p\pi(A_x),\qquad b_y=\pi(B_y)b_q,\qquad
                            c_z=a_p\pi(C_z)b_q
$$
for a unique homomorphism $\pi:U\to G$. This follows by normalizing the given equations and using the presentation. Thus (3) and its uniformity over every quotient hold simultaneously even for families chosen after the table is given. One may discard $o(n)$ additional vertices on each part to make all remaining fibres of (2) have sizes $(1+o(1))n/|U|$ uniformly, allowing $o(|U|)$ missing names. This is immediate from total variation.

## 3. Integer presentation

The abelianization of (2) is the cokernel on the free abelian vertex module of the columns
$$
        e_x+e_y-e_z\quad ((x,y,z)\in T_0),\qquad e_p,\ e_q .
$$
It is finite of order at most $|U|=o(n)$. Thus the columns span the rational module. Their integral index is $o(n)$. Over $\mathbb F_\ell$ the codimension is at most $\log_\ell |U|$ for each prime $\ell$, since any independent system of $d$ additive coordinate maps gives a surjection to $\mathbb F_\ell^d$. Removing the two unit columns adds exactly two to the codimension over every field by the two independent constant input shifts. If the original table already had minimum degree $\Omega(n)$ no core deletion is needed in §§2–3.

These results concern saturated sequences and exact relations on the specified core. The deletion of $o(n^2)$ additional entries can change the presentation. The argument does not compare the groups before and after such a change.
