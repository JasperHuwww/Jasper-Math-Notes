# The crossing trace over a finite group of names

[Provisional hand proof.] Use the half-density regime in [saturated names](../saturated-names.md) with $o(n^3)$ ordered occupied squares at all three pivots. Take its recovered group or any group of exact names after deleting $o(n^2)$ entries for which the same class and rectangle conclusions hold. Write $G$ for this group, $m=|G|=o(n)$ and $k$ for the number of its conjugacy classes. The ordinary count $\mathcal N$ includes repetitions. Then
$$
     \frac{\mathcal N}{n^4}=n\nu\ \ge\
           \frac1{16}+\frac{m+k}{256}-o(1+m).                      \tag{1}
$$
In particular the coefficient multiplying a growing **abelian** order is at least $1/128$. For a general group $k$ may be $o(m)$. The intermediate transposed bound (4) retains its relative accuracy in $k$ even then. For small groups keep also [eight endpoints (9)](eight-endpoints.md), which can be stronger. The near-equality hypothesis of eight endpoints (11) at limiting density $1/2$ is excluded when $\liminf k/m>0$ and $m\to\infty$ in this regime. There is no assertion of a nontrivial group or of a strict density gap.

## 1. Finite comparison

Let $E$ be the correct subtable, so that its row, column and letter names satisfy $i j=l$ exactly. Use the crossing graph of [intercalate trace §1](../intercalate-trace.md) on positions $(x,y)$, adjacent to $(x',y')$ if the two entries $E(x,y')$ and $E(x',y)$ exist and are the same letter. Its fourth trace is the transposed count $\mathcal N_{\rm tr}(E)$. For clarity a closed walk of length four with vertices $(x_r,y_r)$ uses the rectangles on rows $x_0,x_2$ and columns $y_1,y_3$ and on rows $x_1,x_3$ and columns $y_0,y_2$. Their letter arrays are transposes, and each ordered such pair specifies the walk. Repeated vertices are allowed.

Assign each position a sign and keep only edges joining opposite signs. Also allow discarding positions. Suppose every type $(i,j,\sigma)$ now has at most $M$ positions. Pad each type with isolated points to exactly $M$ positions and write $A$ for the resulting adjacency matrix, $d=2m^2 M$ for its size and $L=\sum_{v,w} A_{vw}$ for its ordered mass. Use the following base graph $C$ on $G^2$, and the matrix $D$ including sign reversal,
$$
     (i,j)\longmapsto(i g,g j)\qquad(g\in G),\qquad
     D=C\otimes\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Indeed $i j'=i' j$ means exactly $g=i^{-1} i'=j'j^{-1}$. These graphs are symmetric. On **every** edge of $C$ the entry of $C^3$ is $mk$. Three steps $s,t,u$ require $stu=uts=g$. Eliminating $t$ and writing $s=g x$, $u=g y$ leaves $y x^{-1}y^{-1}x=1$. The number of commuting pairs is $mk$ since every conjugacy class contributes $m$ in the sum of centralizer sizes. Consequently $\operatorname{tr}D^4=2m^4 k$.

Set $P=D\otimes(\mathbf 1\mathbf 1^{\mathsf T}/M)$, with $\mathbf1$ of length $M$. Then
$$
 \operatorname{tr}P^4=R=2m^4 k,\quad
 (P^2)_{vv}=m/M,\quad
 T=\operatorname{tr}(A P^3)=mk L/M.
$$
No uniform distribution over the allowed edges has been assumed. Frobenius Cauchy applied to $AP$ and $P^2$ gives $\operatorname{tr}(A^2P^2)\ge T^2/R$. The diagonal contribution on the left is $(m/M)L$ because $A$ is a symmetric zero-one matrix. Apply Cauchy off the diagonal against $P^2$ and separately on the diagonal of $A^2$ to obtain
$$
 \mathcal N_{\rm tr}(E)\ge\operatorname{tr}A^4
 \ \ge\ \frac{L^2}{d}+
       \frac{\big(T^2/R-(m/M)L\big)_+^2}{R}.                      \tag{2}
$$
Using all of $R$ as the second denominator only weakens the inequality. The first comparison uses entrywise nonnegativity before the padding. This argument keeps the diagonal term even when $m$ stays bounded.

## 2. Transfer at the half cap

Take sign $+$ on occupied positions of $E$ and $-$ elsewhere. The original correct subtable has $(1/2+o(1))n^2$ entries. If $d_z$ are the letter degrees, the ordered crossing mass before sign restriction is $\sum_z d_z^2\ge(1/4-o(1))n^3$. Its mass of double positives is $o(n^3)$ by the square hypothesis. The number of positive first ends is $(1/8+o(1))n^3$. Indeed for each $z$ count occupied positions on the product of its row and column supports. The half cut gives $d_z^2/2+o(n^2)$ uniformly, and $\sum d_z^2=(1/4+o(1))n^3$ by the degree cuts on another projection. The cuts also follow by using the unary restrictions of [unequal names](../unequal-names.md) with trivial names at half density. Deleting $o(n^2)$ entries changes all these cut estimates by $o(n^2)$. Thus the ordered mass with opposite signs is $(1/4+o(1))n^3$.

All but $o(m^2)$ pairs of names have each sign occurring $(1/2+o(1))n^2/m^2$ times uniformly, by saturated names §§2–3, in particular its (3) and the uniform retained class sizes. Drop the other pairs entirely. They cover $o(n^2)$ positions by the class size upper bound, and degree in the crossing graph is at most $n$ by Latin uniqueness. Pad the remaining types, including empty ones, to a common integer
$$
            M=(1+o(1))n^2/(2m^2),\qquad L=(1/4+o(1))n^3 .        \tag{3}
$$
Here $m=o(n)$ permits rounding and $d=(1+o(1))n^2$. The ratio of $(m/M)L$ to $T^2/R$ is $2m^3 M/(kL)=O(m/(kn))=o(1)$. Substituting into (2) gives
$$
          \mathcal N_{\rm tr}(E)/n^4
              \ \ge\ 1/16 + 2k/256 - o(1+k).                     \tag{4}
$$


## 3. Pay separately for the incompatible orientation

Let $N(w)$ be the number of ordered rectangles in $E$ with physical letter array $w$ in reading order. Thus $\mathcal N(E)=\sum N(w)^2$ and $\mathcal N_{\rm tr}(E)=\sum N(w)N(w^{\mathsf T})$. A possible name array for the four letters has the form
$$
          \begin{pmatrix}a&b\\ c&c a^{-1}b\end{pmatrix}.
$$
Indeed $a=i j$, $b=i j'$, $c=i' j$. The transposed array is possible at name level exactly when $c a^{-1}b=b a^{-1}c$, i.e. $a^{-1}b$ commutes with $a^{-1}c$. For independent uniform $i,i',j,j'$ the triple $a,b,c$ is uniform on $G^3$, since choosing $i$ fixes the other three inputs. Thus the incompatible proportion is $p=1-k/m$.

For every physical word with a possible name array and impossible transpose, $N(w^{\mathsf T})=0$. Hence
$$
       \mathcal N(E)-\mathcal N_{\rm tr}(E)
       =\tfrac12\sum_w(N(w)-N(w^{\mathsf T}))^2
       \ \ge\ \sum_{w\ {\rm incompatible}} N(w)^2.              \tag{5}
$$
Both orientations in the full square sum pay for the displayed one. The number of these possible words is at most $p m^3((1+o(1))n/m)^4$. Their rectangle mass is $(p/16+o(1))n^4$, by [saturated names §3 (4)](../saturated-names.md) with the incompatibility test on the four input names. Correcting exceptional entries costs $o(n^4)$ since each entry lies in at most $4n^2$ ordered rectangles. Missing names and the change from equal class sampling to uniform physical inputs cost $o(1)$ in normalized mass. Cauchy therefore gives at least $(p/256-o(1))m n^4$ in (5), using $(p/16-\eta)_+^2/p\ge p/256-\eta/8$ for $p>0$ and zero when $p=0$. Combining with (4) and monotonicity of the ordinary count gives (1). In particular one must not take the crossing fourth trace to be the full ordinary count for a noncommutative chart.

The finite checks in [the accompanying script](check_crossed_name_trace.py) test the group identities, the padding inequality and the separation of word sums. They do not prove the half-regime hypotheses.


## 4. Comparing the names before and after deletions

Here the second chart is discrete, and may be chosen after the table. Use the same half-regime hypotheses. Assume the three maps $A,B,C$ into $G$ are each within $o(1)$ in total variation of uniform, and $A_x B_y=C_z$ on all but $o(n^2)$ occupied triples. They can come from the normalized universal group of [exact names §2](../exact-names.md) on its almost full core. Let $\widehat A,\widehat B,\widehat C$ be **any** other maps into any group $H$ satisfying the equation on all but $o(n^2)$ occupied triples. Missing vertices can be extended arbitrarily when their number is $o(n)$. Then either the other maps are of the form
$$
   \widehat A_x=u\pi(A_x),\qquad \widehat B_y=\pi(B_y)v,\qquad
   \widehat C_z=u\pi(C_z)v                                         \tag{6}
$$
apart from $o(n)$ vertices per part, with $u,v\in H$ and a homomorphism $\pi:G\to H$, or on a subsequence
$$
         n\nu\ge 1/16+(2m+k)/256-o(1+m).                           \tag{7}
$$
If both groups are abelian the last numerator $2m+k$ can be replaced by $4m$. Thus an upper bound below the displayed threshold by a fixed positive multiple of $1+m$ suffices for (6) for **every** such sequence of second charts. At growing abelian $m$ the threshold coefficient is $3/256$ for arbitrary targets and $4/256$ for abelian targets, compared with $2/256$ from (1). The assertion concerns almost all vertices. It neither implies isomorphism of the two presentations nor prevents extra generators supported on exceptional vertices.

Apply [exact names §1](../exact-names.md) to the joint equation in $G\times H$, with the union of the two exceptional entry sets. It gives a finite subgroup $V\le G\times H$ and origins $a,b$ such that the three joint laws are within $o(1)$ of uniform on $aV,Vb,aVb$. The first projection of $V$ is all of $G$. A proper subgroup has a coset of uniform mass at most $1/2$ and cannot support the first marginal up to this error. With $r$ the size of the kernel of this projection, $|V|=rm$. Whenever $r=1$, $V$ is the graph of a homomorphism $\pi:G\to H$. Write $a=(a_1,a_2)$ and $b=(b_1,b_2)$. Membership in the three cosets gives (6) with $u=a_2\pi(a_1)^{-1}$ and $v=\pi(b_1)^{-1}b_2$. This works on every index with $r=1$.

Otherwise take a subsequence with $r\ge2$. Normalize the three joint names on their cosets by the two origins. Discarding $o(n)$ exceptional vertices and classes of nonuniform size gives the required class sizes for $V$. The equation is still correct on all but $o(n^2)$ entries and missing classes have negligible uniform mass. The restrictions and rectangle law for the normalized names follow from saturated names §§2–3, applied to this joint exact target. Since a surjection induces a surjection on conjugacy classes, $k(V)\ge k$. Apply (1) with $|V|$ and $k(V)$. An error $\eta_n |V|$ with $\eta_n\to0$ is absorbed before using $|V|\ge2m$, since the net coefficient on $|V|$ is positive. This proves (7). When both groups are abelian $k(V)=|V|$, proving the last improvement.

In particular the argument can use the second universal presentation on a minimum-degree core obtained after arbitrary $o(n^2)$ entry deletions. The small error hypothesis on that chart is with respect to the original table. If the second group also has nearly uniform names, the homomorphism in (6) is onto by the same coset argument. If the second core is contained in the first, the first chart restricts to that core and factors exactly through its normalized presentation up to origins. Its restricted three laws are still near uniform. In this **nested** case, under the strict upper condition and for the two full normalized presentations, the two surjections imply equal orders and isomorphism for all sufficiently late indices. The containment requirement includes both the vertices and the retained entries.


## 5. A gain even when the commuting probability tends to zero

In this section compare to the **actual** support bound on the correct mark $E$. Let $\mathcal P$ be all physical letter words with a possible group name array, including repetitions, and $\mathcal I$ those for which the transposed name array is possible as well. Put $B=|\mathcal P|$, $B_0=|\mathcal I|$, $S=\sum N(w)$. For every scalar $\lambda\ge0$ one has the finite estimate
$$
 \mathcal N(E)\ge 2\lambda S-\lambda^2 B+
          \big(\sqrt{\mathcal N_{\rm tr}(E)}-\lambda\sqrt{B_0}\big)_+^2 .
                                                                    \tag{8}
$$
In fact the surplus over the first two terms is $\|N-\lambda{\bf1}_{\mathcal P}\|_2^2$. Restrict to $\mathcal I$ and use the reverse triangle inequality, noting $\|N{\bf1}_{\mathcal I}\|_2^2\ge\mathcal N_{\rm tr}(E)$ by Cauchy on the transposed pairs. This also applies without the half-regime assumptions.

In the setting of (1), $B=(1+o(1))n^4/m$ and $B_0\le(1+o(1)) k n^4/m^2$ by the class sizes and the name test in §3. For the lower bound on $B$, all but $o(m^3)$ possible name arrays avoid every missing class by the uniformity of each coordinate. Also $S=(1/16+o(1))n^4$ by the half cut or the rectangle input. Taking $\lambda=S/B$ in (8) and using (4) gives
$$
 \frac{\mathcal N(E)}{n^4}\ \ge\ \frac{S^2}{B n^4}
       +\frac{\big(\sqrt{16+2k}-\sqrt{k}\big)^2}{256}
       -o(1+k).                                                    \tag{9}
$$
In particular the excess over the measured support benchmark is at least $((\sqrt 2-1)^2/256-o(1))k$ for **every** growth of $m$. Replacing that benchmark by $m/256$ without controlling its error at scale $k$ would lose this conclusion.

For an exact submark of a full group lift with all fibres of size $n/m$, no errors in the group equation, and exactly $\lfloor n^2/2\rfloor$ entries, the replacement is valid as a lower bound. Keep all physical letters in $\mathcal P$ whether used or not. Here $B=n^4/m$, $B_0=kn^4/m^2$ and $S\ge(1/16-O(n^{-2}))n^4$ by Cauchy for rectangles. Use $\lambda=m/16$ in (8) and keep the original mark in §2. The block occupancies are near uniform in mean by the pair estimate for the exact group chart at the half cap. Thus
$$
       n\nu\ \ge\ m/256+
           \frac{\big(\sqrt{16+2k}-\sqrt{k}\big)^2}{256}
             -o(1+k).                                             \tag{10}
$$
For instance, on any such sequence where $m=o(n)$ and $n\nu\le m/256+o(k)$, the sum of the three ordered occupied-square counts is $\Omega(n^3)$. Otherwise take a subsequence where all three are subcubic and apply (10). This is a sufficient criterion on the **mark's** ordinary count. A comparable estimate on the full host alone does not give it. When $k/m$ is bounded below, (1) gives a better growing-order constant.

