# A uniform one-third mask with no successful external centre in four colours

[Counterexample, provisional, priority independent review]

## 1. Statement

The negative result of [masked obstruction §§1–4](masked-obstruction.md) can be made uniform over the fibres, improving the total retained fraction to **exactly one third**. In fact take any base Steiner triple system of order $M\ge7$, not necessarily binary. Use full Latin tables above its blocks. There is a four-colouring and a choice of a third of each actual fibre such that for every transversal containing two retained points and every external base point $w$, at least one of the three hits has no retained partner over $w$ in the transversal colour. This is the weaker event in [masked transversals (1)](masked-transversals.md) with no restriction on the other endpoint of the middle spoke.

Let $F(p,w)$ be the third point on the base line through distinct points $p,w$. Orient every base line cyclically. For a colour $c=(c_+,c_-)$ of two bits let $f_c(p,w)$ be its bit in the direction from $p$ to $w$, using the orientation on that line. In particular
$$
                   f_c(p,w)=f_c(w,F(p,w)).                            \tag{1}
$$
Through a fixed vertex the directions to its two partners on one line use different bits of $c$.

## 2. Point types and two retained inputs

Set $m=2^{M-1}$, $b=3m$. Use these disjoint types over every base point $p$.

* Retain type $R$, with one bit $L_p(w)$ for every other base point. There are $m$ such points.
* Type $N$ has one bit $Y_p(w)$ for every other base point and an additional bit $e_p$. There are $2m$ such points.

On a base line $\{u,v,p\}$ start with all pairs of retained inputs at $u,v$. Their colour $c$ is uniquely specified by
$$
                 L_u(v)=f_c(u,v),\qquad L_v(u)=f_c(v,u).
$$
Use as third point a type $N$ at $p$ given by
$$
 \begin{split}
      Y_p(u)&=L_u(v),\qquad Y_p(v)=L_v(u),\\
      e_p&=L_u(p)+L_v(p),\\
      Y_p(w)&=1+L_u(w)+L_v(w)+f_c(u,w)+f_c(v,w)+f_c(p,w)
                                 \qquad(w\notin\{u,v,p\}).
 \end{split}                                                         \tag{2}
$$
Use all three choices of $p$ in this rule. For fixed $R_u$ and $N_p$ the remaining $R_v$ exists if and only if $Y_p(u)=L_u(v)$. In that case recover $L_v(u)$ and $L_v(p)$ from the first two rows, the colour from the first row and all other bits from the last row. This also proves uniqueness after swapping $u,v$. No pair with two points of type $N$ has yet been used.

## 3. Completing all the Latin tables

Perform this separately on each base line. A type $N$ point at each position has a type label $T$ taking four values, given by **two distinct bits addressed outside the base line**. In particular each label is equally frequent after fixing any one of the two in-line bits. The choices of external addresses can be made independently for each base line.

Fix $z$ for the only retained position, and denote the others by $x,y$. The remaining $R_z,N_x$ pairs and $R_z,N_y$ pairs are precisely those with
$$
                   Y_x(z)=1+L_z(y),\qquad Y_y(z)=1+L_z(x)
$$
respectively. Require $T_x=T_y$. For each pair of values $a=L_z(x),d=L_z(y)$ and each common label $t$, use a full Latin table on the three classes
$$
   \{R_z:(L_z(x),L_z(y))=(a,d)\},\quad
   \{N_x:Y_x(z)=1+d,\ T_x=t\},\quad
   \{N_y:Y_y(z)=1+a,\ T_y=t\}.
$$
Each has size $m/4$. For instance identify each with a binary vector space and impose sum zero. A remaining pair with $R_z$ specifies the parameters uniquely. Conversely every pair $N_x,N_y$ with common label specifies them uniquely. Apply this for each choice of $z$. The only unused pairs are now pairs of $N$ points of different labels.

Identify the four labels with $\mathbb F_4$. In any fixed order of the three positions impose
$$
                 T_3=\omega T_1+(1-\omega)T_2,\qquad
                 \omega\notin\{0,1\}
$$
on distinct first and second labels. The expression is Latin and equals either input only on the diagonal. Thus it completes all distinct label pairs in any positions to three distinct labels. For each of these label triples take a full Latin table on the three classes of size $m/2$. This uses every remaining pair exactly once. No two-retained pair is added.

## 4. Colouring the completion and checking all queries

On a one-retained block with retained point over $z$ prescribe the two bits of $c$ by
$$
                      f_c(x,z)=Y_x(z),\qquad f_c(y,z)=Y_y(z).
$$
They are different coordinates by cyclic orientation. Blocks with no retained point can have arbitrary colours. The following two restrictions now hold for **every** pair containing a retained point, regardless of which completion rule applies.

1. For a pair of retained points over $u,w$ the colour satisfies $L_u(w)=f_c(u,w)$, and likewise in reverse.
2. For a point of type $N$ over $p$ and a retained partner over $w$ the colour satisfies $Y_p(w)=f_c(p,w)$. On a one-retained block this is the definition. On a two-retained block this follows from (2) and (1).

A transversal with two retained inputs necessarily comes from (2). For any $w$ off that line suppose each of its three points has a retained partner in the true colour $c$. They need not be the same partner. The two restrictions give
$$
              L_u(w)=f_c(u,w),\quad L_v(w)=f_c(v,w),
                     \quad Y_p(w)=f_c(p,w).
$$
These contradict (2). Thus even a single query of the kind specified in §1 is impossible.

## 5. Full systems and limits

Here is a self-contained filling with one common extra point. Since $M$ is odd, $3m=12\cdot 4^{(M-3)/2}$. Partition each fibre into groups of size 12 indexed by the points of the affine space of dimension $(M-3)/2$ over $\mathbb F_4$. Its lines of size four cover every pair of indices exactly once. On each line use four groups of size 12 as follows. In the affine plane over $\mathbb F_3$ delete one point and its incident lines. The remaining eight points are partitioned by the deleted lines into four pairs, and the remaining triples cover all pairs between distinct groups and no others. Inflate each of the eight points to six and replace each surviving triple by a Latin table of order six. This gives exactly the desired intergroup pairs. The four groups can be identified with the given four groups of size 12 by arbitrary bijections independently on each index line.

In every group together with the common extra point use the translates modulo 13 of $\{0,1,4\}$ and $\{0,2,7\}$. Their directed nonzero differences cover every nonzero residue once. This fills the remaining pairs, including each pair with the common extra point, exactly once throughout the system. The colouring on all added blocks is arbitrary. Among all points the retained fraction is now $Mm/(3Mm+1)$, with the original $1/3$ exact on each fibre.

The transversal obstruction alone does not require any filling. It concerns a fixed prescribed mask and is compatible with a positive count for another class selected separately at each test. No absence assertion for unmasked monochromatic sails or other four-block sets follows.

## 6. Finite tests

The [checker](check_third_mask.py) verified 290,304 ordered-position pair incidences for the complete tables, testing both cyclic orientations and two through four external addresses. These include the genuine Fano count with four external addresses. The first two counts are smaller local models only. It also checked the restrictions of §4 on every such block containing a retained input, the 864 intergroup pairs and 78 pairs of the two small filling systems. A separate 86,360 base comparisons test the prefix ordering of [masked obstruction §6](masked-obstruction.md).

