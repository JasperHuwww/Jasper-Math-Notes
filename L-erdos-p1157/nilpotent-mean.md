# An inverse translation average on a nilpotent group

[PROOF, provisional hand proof] We need an infinite version of one part of [group crossing §2](ramsey/group-crossing.md). The action can be arbitrary. In particular it need not be the regular representation.

## 1. An auxiliary group and a choice of mean

Let $W$ be free nilpotent of class at most $c\ge1$ on countably infinitely many generators. For every finite list of words $I$ a step $t$ is called fresh for $I$ here if it has a word representative with one generator occurring exactly once, with exponent $1$ or $-1$, and that generator does not occur in the fixed readings of $I$. Fix readings of all elements once and for all when naming a list. A substitution of independent uniform elements of any finite group of class at most $c$ sends such a $t$ to a uniform element independent of the readings of $I$.

There is an inversion-symmetric two-sided invariant mean $m$ on $W$ for which steps fresh for each fixed finite list have mass one. For clarity, first construct finitely supported probabilities approximately invariant in $\ell^1$ under any finite set of left shifts, with any given positive tolerance. For abelian groups convolve uniform laws on long progressions along the specified shifts. For a central extension first take such a law in the quotient and lift it using any section. The finite set of translation errors of the section on the support can be absorbed by multiplying by an independent central element approximately invariant under these errors. The quotient and central costs add by the triangle inequality. Induct on the nilpotency class.

Take finite sets increasing to $W$ and tolerances tending to zero. At each stage draw independent $u,v$ from this left approximately invariant law and put
$$
                          t=u z^{\pm1}v^{-1},
$$
where the sign is fair and $z$ is a generator outside the finite support readings and all the current test words. These laws are inversion symmetric and approximately invariant on both sides, by varying just $u$ or $v$. Any weak-star cluster point as means on bounded functions has the required properties. All iterated means below have a specified order. We do not interchange two arbitrary invariant means.

## 2. Spectral estimate

For any nilpotent $W$ of finite class with a symmetric two-sided invariant mean, let $U,V$ be two commuting unitary representations on a common Hilbert space, and put
$$
               D_t=U_t V_t^{-1},\qquad M=m_t D_t
$$
by weak averaging of matrix entries. Then
$$
                            -I/2\ \le M\le I.                  \tag{1}
$$
This includes real orthogonal representations by complexification. Self-adjointness follows from inversion and the norm is at most one. For abelian $W$ the average is the orthogonal projection onto invariant vectors, by translation invariance.

Suppose the class is $c\ge2$ and let $Z=\gamma_c W$. The range of $M$ lies in the joint subspace where $U_z=V_z$ for all $z\in Z$, since $D_{zt}=D_zD_t$. Its orthogonal complement is therefore killed. On this subspace use induction where $Z$ acts trivially, pushing the mean to $W/Z$. It remains to treat the span of the subspaces on which
$$
           z=[u,v]=uvu^{-1}v^{-1},\quad v\in\gamma_{c-1}W,
            \qquad |U_z-I|\ge\epsilon I                       \tag{2}
$$
for some $\epsilon>0$. These subspaces are the ranges of the corresponding central spectral projections. They reduce $U,V,M$. Their closed span is the required complement since the commutators generate $Z$. Bounds on them pass to the span by taking disjoint differences of any finite list of these commuting projections.

Fix (2). For $N$ positive write $P_N(T)=N^{-1}\sum_{b=0}^{N-1}T^b$. At any fixed $t$,
$$
            B=N^{-1}\sum_{b=0}^{N-1}D_{v^b t}
                 =P_N(T)D_t,\qquad T=D_v V_{[v,t^{-1}]}.
$$
Indeed $U_v D_t V_v^{-1}=D_v V_{[v,t^{-1}]}D_t$ and this multiplier commutes with $U_v$. The commutator is central. Also $T'=D_t^*TD_t$ differs from $D_v$ by central multipliers only. We have
$$
   U_u T U_u^*=U_z T,\qquad
   V_u T' V_u^*=V_z^{-1} T'.
$$
In each case the two unitaries compared commute and their joint spectral values differ by at least $\epsilon$. For $|w|=1$, $|P_N(w)|\le\min(1,2/(N|1-w|))$ with the usual convention at one. Thus by the spectral theorem
$$
 \begin{split}
       |P_N(T)|+ U_u |P_N(T)| U_u^*&\le (1+4/(N\epsilon))I,\\
       |P_N(T')|+ V_u |P_N(T')| V_u^*&\le (1+4/(N\epsilon))I.
 \end{split}
$$
These are respectively the sums of the two left absolute values and the two right absolute values of $B$ and $U_u B V_u^{-1}$. In particular
$$
                     \|B+U_u B V_u^{-1}\|\le1+4/(N\epsilon).
$$
To see this, bound each matrix coefficient of an operator $C$ by the geometric mean of the input quadratic form of $|C|$ and the output quadratic form of $|C^*|$, then use Cauchy on the two terms. Averaging over $t$ gives $2M$ on the left before taking the norm, by left invariance for both $v^b t$ and $u v^b t$. Sending $N$ to infinity proves (1).

## 3. Correlation conventions

If $k(h,j)$ is a bounded real positive semidefinite kernel on $W$ invariant under simultaneous left translation, write it as $\langle a_h,a_j\rangle$ via the Hilbert completion of its formal span. Then
$$
                         m_t k(1,t)\ge0.                       \tag{3}
$$
In fact the mean projects onto the invariant vectors in the translation representation. In particular this quantity is at least the squared projection onto any one invariant unit vector in a realization. This applies also to iterated averages of Gram matrices, since positivity and finite identities persist under means.

The kernel $k$ need not be stationary for the separate formula
$$
             m_i m_j \langle a_i,a_j\rangle
                    =\|m_i a_i\|^2                            \tag{4}
$$
on any bounded family of vectors. Here $m_i a_i$ denotes the weak mean. Formula (4) follows by testing the inner mean against a fixed vector and then doing the same for the outer mean.

## 4. A locally finite normal subgroup

More generally (1) holds if $W$ is countable with a locally finite normal subgroup $N$ and nilpotent quotient. Such a group has the approximately invariant probabilities needed in §1. To lift a left approximately invariant probability on the quotient use representatives with a random kernel factor on the **right**. The finitely many errors on the support lie in a finite subgroup of $N$, and the kernel factor can be uniform on it.

Here are details of the spectral extension. We have
$$
           U_h M=M V_h,\qquad V_h M=M U_h,
$$
by left and right invariance respectively. Thus $M^2$ commutes with both actions. For any normal subgroup $D$, the two projections to $U_D$-fixed and $V_D$-fixed vectors commute and are interchanged by $M$ in this intertwining sense. In particular their joint fixed space reduces $M$. A norm bound on the complement of the $U_D$-fixed space implies the same bound on the complement of the $V_D$-fixed space by taking adjoints, and on the closed sum by commutation with $M^2$.

First take $D=N'$. For any finite $H\le N$ write
$$
      \mathbb E_{h\in H} D_{ht}
            =\left(\mathbb E_{h\in H} U_h V_{t^{-1} h^{-1}t}\right)D_t.
$$
The parentheses average two commuting representations of $H$ with inversion on the second. On output orthogonal to the $U_{H'}$-fixed vectors the norm is at most $1/2$ by finite Schur orthogonality. This holds with arbitrary multiplicity. Averaging over $t$ preserves the bound. Exhaust $N$ by increasing finite subgroups. The $U_{H'}$-fixed projections decrease to the $U_{N'}$-fixed projection. Hence on the part left to consider we may factor both representations through $W/N'$.

Write $A=N/N'$ and work in this quotient. Fix $v\in A, u\in W/N'$ and $z=[u,v]$. At a fixed $t$, averaging $D_{ht}$ for $h\in\langle v\rangle$ gives $B=P D_t$, where $P$ projects onto equality of $U_v$ and $V_{t^{-1}vt}$. The right absolute value $P'=D_t^* P D_t$ projects onto equality of $U_{t^{-1}vt}$ and $V_v$. All these projections and their conjugates by $U_u,V_u$ commute since $A$ is abelian and normal. In particular
$$
        P+U_u P U_u^*\le I+1_{U_z=I},\qquad
        P'+V_u P' V_u^*\le I+1_{V_z=I}.
$$
Indeed membership of both ranges on the left of the first comparison implies $U_v$ and $U_{uvu^{-1}}$ agree, and similarly for the second. On an input orthogonal to $V_z$-fixed vectors and an output test orthogonal to $U_z$-fixed vectors, Cauchy as in §2 bounds the pairing with $B+U_u B V_u^{-1}$ by the product of the two norms. After averaging, the resulting operator is $2M$. By intertwining, the indicated inputs already map into the indicated output space. Thus $\|M\|\le1/2$ on the complement of $V_z$-fixed vectors.

The projections for these $z$ commute with one another and with $M^2$, so the bound holds on the complement of the $V_{[W/N',A]}$-fixed space. Apply the first paragraph of the argument again. The only remaining quotient has $A$ central and is nilpotent. Section 2 finishes the proof.

## 5. Arbitrary soluble normal subgroups

The spectral estimate (1) holds whenever $W$ has a finite normal series with all terms normal in $W$ and factors abelian or locally finite. This includes every countable soluble group.

First the abelian-normal argument of §4 does not need finite orders. Given $v\in A$ replace the subgroup average by the first $N$ nonnegative powers of $v$. The result at fixed $t$ is
$$
          B=P_N(U_v V_{t^{-1}vt}^{-1}) D_t .
$$
The right absolute value is $|P_N(U_{t^{-1}vt} V_v^{-1})|$. The two output unitaries before and after conjugation by $U_u$ have ratio $U_z$, where $z=[u,v]$. The input ones have ratio $V_z^{-1}$. These operators all commute, since the group elements involved lie in $A$. On the spectral subspace $|V_z-I|\ge\epsilon$ for the input and $|U_z-I|\ge\epsilon$ for the output, the two absolute-value bounds of §2 apply with cost $1+4/(N\epsilon)$. Intertwining maps the indicated input into the indicated output after averaging. Thus on the complement of the joint fixed vectors of $[W,A]$, the norm is at most $1/2$. Only the central image of $A$ remains.

There is a useful way to iterate, since simply quotienting by $[W,A]$ can leave a central extension. More generally let $W$ have a normal series of finite length whose factors are abelian or locally finite. Suppose that on the current reducing subspace the preceding normal term acts centrally, meaning both actions factor through a quotient where it is central. We make the next normal term $L$ central by removing reducing subspaces with the desired norm bound. The trivial subgroup starts this induction.

* If the next factor is abelian, $L'$ is central in the current group. Apply the two-power argument to $u,v\in L$. We still have the displayed formula for $B$ and its right absolute value by the identity $D_{ht}=U_h V_{t^{-1} h^{-1}t} D_t$. The two output unitaries now differ by the central multiplier $U_{[u,v]}$, the input ones by $V_{[u,v]}^{-1}$. Only commutation **within each comparison** is required. Thus we can pass to the quotient by $L'$, using the commuting spectral projections for all these central commutators exactly as above. Now $L$ is abelian, and the first paragraph allows us to make it central.
* If the next factor is locally finite, $L'$ is locally finite. Indeed any fixed finite list in $L'$ can be written using finitely many commutators, and their arguments generate a group $J$ finite modulo a central subgroup $Z$ of index $b$. Such a $Z$ is finitely generated by rewriting words with coset representatives as in [seven images §4](seven-images.md). The transfer map there kills $J'$ and restricts to the $b$th power on $Z$. Thus $Z\cap J'$ is finite and $J'$ is finite. Apply §4 to the locally finite normal subgroup $L'$ to pass to the quotient by $L''$, using only the first norm estimate in §4. Now $L'$ is abelian. Make it central by the first paragraph and treat $L$ by the preceding bullet.

At the end the remaining quotient is abelian and the average is nonnegative. At each reduction we push the mean to the quotient and restrict to the common subspace on which the two actions kill the indicated normal subgroup. All discarded parts have the lower bound in (1). The approximately invariant laws required in §1 also exist for this class. For each extension lift a finitely supported approximately left invariant law of the quotient and multiply on the right by a kernel draw approximately left invariant under the finite list of section errors. The two errors add, just as in §§1 and 4.

## 6. Short proof for arbitrary groups admitting such a mean

[JOINT PROOF, Ramsey observation, local verification] The following argument from the parallel Ramsey session supersedes the structural restriction in the spectral estimate. It suffices to take spectral projections of individual unitaries. No classification of representations is needed. The construction of a mean with fresh steps in §1 is separate.

For $1/2<\alpha\le1$ restrict to $|M|\ge\alpha$, a reducing subspace for both actions since $M^2$ commutes with them. On this space let $T=|M|$ and $S=\operatorname{sign}(M)$. Then $S$ is a self-adjoint unitary interchanging $U$ and $V$. Put $E(X)=m_t U_t X U_t^*$ by weak averaging. We have
$$
             E(S)=MS=T
$$
because $S U_t^*=V_t^*S$. Fix any spectral projection $p$ of one $U_h$, and write $q=S p S$ for the corresponding spectral projection of $V_h$. The projection $q$ commutes with every $U_t$ and $p$ commutes with every $V_t$. Thus $E(p)$ commutes with all $V_t$, including their spectral projections. The identity
$$
                     q S q=(pq) S (pq)\le pq
$$
follows from $p q=q p$, $qS=Sp$, and $S\le I$. Apply the positive map $E$, pulling $q$ through on both sides. This gives
$$
          \alpha q\le q T q\le q E(p) q.
$$
Applying the same argument to the complementary projections shows that on $1-q$ one has $E(p)\le1-\alpha$. Hence $q=1_{(1/2,\infty)}(E(p))$ commutes with every $V_t$. Since this works for all $h$ and all their spectral projections, the $V_t$ commute on the reducing space. The $U_t$ commute there as well by conjugating by $S$. Consequently $t\mapsto U_t V_t^{-1}$ is a representation on this space. Its mean is nonnegative. Taking $\alpha\downarrow1/2$ proves (1).

The computations of §§2,4,5 are independent longer proofs on the stated classes. In particular the left factorization in §§4–5 uses $t^{-1}h^{-1}t$ in the second coordinate, as required by $D_{ht}=U_hD_t V_h^{-1}$.
