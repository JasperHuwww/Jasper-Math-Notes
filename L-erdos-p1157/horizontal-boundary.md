# A nonzero boundary after taking the dimension limit of horizontal ranks

[PROOF, provisional hand proof] This addresses the last-index issue in [adjacent ranks §1](ramsey/horizontal-chain.md). In the setting of [horizontal grading §§1–3](horizontal-grading.md), bounded indicators can satisfy the full subspace conclusion (3) there, have no mass escaping the fixed ranks before thinning, and still have a **nonzero** limiting adjacent-rank term at infinity. Thinning gives the value $-1/4+O(1/p)$ at the reciprocal density itself. The indicators constructed here have many edges. They do not meet the independence hypothesis of the horizontal extremal problem.

## 1. Fourier transform of nonsingularity

Fix an odd prime $p$, an even $m$, $V=\mathbb F_p^m$ and $Z=\bigwedge^2V$. View $z$ as an alternating form on $V^*$ and $\xi\in Z^*$ as an alternating form on $V$. Put
$$
   a_m=\Pr_z(z\text{ is nonsingular})
       =\prod_{j=1}^{m/2}(1-p^{-(2j-1)}),\qquad a=\lim a_m .
$$
Let $\alpha_i(m)$ be the normalized Fourier coefficient of the nonsingularity indicator at any $\xi$ of rank $2i$. Then
$$
             \alpha_i(m)= {(-1)^i a_m\over
                       \prod_{j=1}^i(p^{m-2j+1}-1)}.              \tag{1}
$$
Indeed choose coordinates with $\xi=e_1^*\wedge e_2^*+\eta$, where $\eta$ has rank $2i-2$ on the remaining coordinates starting at 3. Write $z=e_1\wedge u+z_0$ with $u\in H=\langle e_2,\ldots,e_m\rangle$, $z_0\in\bigwedge^2 H$. For nonsingularity one needs $u\ne0$ and the induced bivector on $H/\langle u\rangle$ nonsingular, as is seen by starting a basis with $e_1,u$. This gives the recurrence for $a_m$ with $a_0=1$. Conditional on nonsingularity, $u$ is uniform nonzero and the lifts of the quotient bivector are uniform. Averaging the lifts kills $\eta$ unless $u$ lies in its radical on $H$. There $\eta$ descends with its rank unchanged, and the sum of $e_p(-e_2^*(u))$ over nonzero radical elements is $-1$ since $e_2$ belongs to the radical. Thus $\alpha_i(m)/a_m$ is $-1/(p^{m-1}-1)$ times $\alpha_{i-1}(m-2)/a_{m-2}$, proving (1).

Write $\phi_i=\prod_{j=1}^i(1-p^{-2j})$. The number of frequencies of rank $2i$ is
$$
       N_i(m)=p^{2im-2i^2-i}
               {\prod_{d=0}^{2i-1}(1-p^{d-m})\over\phi_i}.        \tag{2}
$$
Count surjections $V\to\mathbb F_p^{2i}$ and divide by the number of ordered symplectic bases for the standard form. That number is $\prod_{j=1}^i(p^{2j}-1)p^{2j-1}$ by successively picking a nonzero vector, its partner with pairing one, then continuing in their orthogonal complement.

## 2. A bounded example with the subspace property

Take $f(r,z)=1_{\{z\ {\rm singular}\}}$ with mean $x_m=1-a_m$ tending to $x=1-a$. Put $g=f-x_m$. The entire central rank-$2i$ part $g_i$ belongs to $P_{2i}$ because it is independent of $r$. It has constant coefficient $-\alpha_i(m)$ there. Thus with normalized second moments $m_i=\lim_m\|g_i\|_2^2/x_m$,
$$
                     m_i={a^2 p^{-i}\over x\phi_i}.               \tag{3}
$$
There is a uniform summable majorant $O_p(p^{-i})$ already in finite dimension by (1)–(2), since all the corresponding infinite products have positive limits. In particular no mass escapes to infinity. The maximum rank-two pencil mass tends to zero by symmetry, since a plane contains $p+1$ lines and the number of lines tends to infinity. This also applies to the two signs separately by orthogonal projection at each central frequency.

For **all** subspaces $H\le V$ with $\dim H\to\infty$ we have
$$
      \|\mathbb E(f\mid r,\ z\bmod\bigwedge^2H)-x\|_2=o(1).        \tag{4}
$$
Indeed only frequencies vanishing on $\bigwedge^2H$ survive. At each fixed positive rank the fraction of these goes to zero. A uniform surjection as in (2) maps $H$ onto the target with probability $1-o(1)$, by the union bound on the nonzero dual vectors for a random linear map, then conditioning on surjectivity. The uniform tail bound finishes the proof.

## 3. The last term does not go away

Use $S=p^i A$ on $P_{2i}$, where $A$ is the horizontal walk, $h_i=Sg_i$, $K=g_1$, $c_i=p^{1-i}$ and $[u]=\mathbb E u/x_m$. At a central frequency $\xi$ of rank $2i$,
$$
          (h_i)_\xi(r)=-\alpha_i(m)p^i1_{\{r\in\operatorname{rad}\xi\}}.
$$
In $[h_{i+1}K h_i]$ a rank-two frequency and a rank-$2i$ frequency must have disjoint support spaces in $V^*$ to give rank $2i+2$, and this suffices. The resulting radical is the intersection of the two radicals. The horizontal average of the two scaled indicators is therefore $p^{2i+1}p^{-(2i+2)}=1/p$. The fraction of disjoint ordered pairs tends to one at each fixed $i$, again by random surjections. Consequently
$$
 \begin{split}
 b_i&=\lim_{m\to\infty} c_i[h_{i+1}K h_i]\\
    &=-\lim_{m\to\infty}
       {p^{-i}\over x_m}N_1(m)N_i(m)
            \alpha_1(m)\alpha_i(m)\alpha_{i+1}(m)
      =-{a^3\over p x \phi_1\phi_i}.                              \tag{5}
 \end{split}
$$
Here $m$ tends to infinity through even integers. In particular $b_i$ has a strictly negative limit as $i\to\infty$ although at fixed finite dimension the terminal edge has value zero. All rank masses in (3) are summable. Fixed-rank grading, boundedness of the indicator, subspace balance and even tightness of the rank masses do not justify telescoping to a zero terminal value.

## 4. Thinning to the reciprocal

Fix $t\in(0,1)$, independently keep each singular $z$ with probability $t$, and use the same choice at all $r$. There exist deterministic choices retaining (4) with mean $tx+o(1)$ and replacing (5) by $t^2 b_i$ simultaneously for every fixed $i$.

Here are details on the simultaneous choice. Write $N=|Z|$ and $e$ for the thinned function minus $tf$. Its expected total Fourier mass on ranks at most $2\lfloor\sqrt m\rfloor$ is at most $N^{-1}\sum_{i\le\sqrt m}N_i(m)=o(1)$ by independence and (2). For each $H$, the mean absolute value of the average of $e$ on cosets of $\bigwedge^2H$ has expectation at most $|\bigwedge^2 H|^{-1/2}$ by the second moment. Changing one retention bit changes this statistic by at most $1/N$. Hence its upper deviation by $1/m$ has probability at most $\exp(-2N/m^2)$. For completeness, expose the bits one by one. The conditional expectation increments have mean zero and conditional range of length at most $1/N$, so their exponential moments at $\lambda$ are at most $\exp(\lambda^2/(8N^2))$ by integrating twice the variance bound under exponential tilting. Take $\lambda=4N/m$. The union bound over at most $p^{m^2}$ subspaces and Markov on the low-rank mass give the claimed choice. Absolute-mean control implies squared-mean control since $|e|\le1$.

At each fixed rank the change from the scaled functions is now $o(1)$ in $L^2$. The trilinear average for that rank is continuous here. In the raising part every fixed output has only $O_{p,i}(1)$ decompositions, since both summand supports must lie inside its support. Apply Cauchy there and sum squares, using the factor $1/p$ already computed for the horizontal average. The normalization changes from $x$ to $tx$, giving the factor $t^2$.

In particular take $t=1/(2px)$, allowed since $x\ge1/p$. Then the density tends to $1/(2p)$ and
$$
        \lim_m c_i[h_{i+1}K h_i]
          =-{a^3\over4p^3x^3\phi_1\phi_i}
          =-1/4+O(1/p)
$$
uniformly in $i$ **after** the dimension limit. Tightness was only asserted before thinning. In both examples the signed first-layer masses are quite different from those required at the horizontal maximum. In fact for the first central rank one has $\langle g_1,Sg_1\rangle=\|g_1\|_2^2/p$, by averaging the radical indicator. More generally the same computation gives a nonnegative contribution to $\langle g,Ag\rangle$ on every rank, so the horizontal pair density is at least the square of the mean. Any attempt to eliminate this boundary in the independent-set problem must use additional information, for instance the negative first-layer bias or the edge constraint itself.

## 5. Exact asymmetric law with all odd moments zero

There is a further obstruction even on a single pure negative eigenspace. Return to the unthinned singularity indicator. The field
$$
                        F=P_2^- f=(K-SK)/2
$$
has limiting law on the following atoms, indexed by **all** integers $d\ge0$. Put $\psi_d=\prod_{j=1}^d(1-p^{-j})$. The atom and its probability are
$$
   \boxed{\quad y_d={a\over 2(p+1)}\,(-1)^{d+1}p^d,\qquad
                  w_d={a\,p^{-d(d+1)/2}\over\psi_d}.\quad}        \tag{6}
$$
This law and its reflection are mutually singular, yet their moments agree to every order. Thus the restriction to actual projections of bounded indicators satisfying (4) does not generally turn [horizontal grading (2)](horizontal-grading.md) into symmetry of the limiting law.

To compute the law write $c=\operatorname{corank} z$ and $N=p^m$. At fixed $z$ one has
$$
   \sum_{\operatorname{rank}\xi=2}e_p(\xi(z))
                 ={N(p^c-p-1)+p\over p(p^2-1)}.                  \tag{7}
$$
Indeed, the sum over all covector pairs $l,l'$ with frequency $l\wedge l'$ is $Np^c$ by orthogonality. Remove $N+(N-1)p$ dependent pairs and divide by $|\operatorname{SL}_2(\mathbb F_p)|=p(p^2-1)$, the number of ordered pairs giving the same nonzero bivector. Multiply by $-\alpha_1(m)=a_m/(p^{m-1}-1)$ to obtain $K$. For $SK$ and $r\ne0$, use (7) for the projected bivector on $V/\langle r\rangle$, of corank $c'$, with ambient size $N/p$ and an extra factor $p$ from the walk. Thus in the limit the two fields have the joint representation
$$
            K={a\over p^2-1}(p^c-p-1),\qquad
           SK={a\over p^2-1}(p^{c'}-p-1).
$$
The exceptional $r=0$ has probability $1/N$ and there $SK=pK$.

Given $c$ the transition is to $c'=c+1$ with limiting probability $p^{-c}$ and otherwise to $c'=c-1$. Indeed the first case means $0\ne r\in\operatorname{im}z$ and the rank drops by two, by using a symplectic basis with first vector $r$ on the support. Outside the support the rank is unchanged. For even $c$ the limiting probability of corank $c$ is
$$
                 {a\,p^{-c(c-1)/2}\over\psi_c}.
$$
This follows by choosing the radical then a nonsingular alternating form on the quotient. More explicitly the finite probability includes $a_{m-c}$ in place of $a$ and the extra factor $\prod_{j=0}^{c-1}(1-p^{j-m})$. These expressions give uniform summable bounds against $p^{qc}$ for every fixed $q$, so all the joint moments converge, including the assertion that the exceptional $r=0$ contributes negligibly. Taking $d=\min(c,c')$ gives (6).

One can check the odd moments directly. For $b_d=p^{-d(d+1)/2}/\psi_d$ let $H(z)=\sum_{d\ge0} b_d z^d$, an entire function. The coefficient recurrence gives $H(z)=(1+z/p)H(z/p)$, so $H(-p^q)=0$ for every positive integer $q$. For odd $q$ the $q$th moment of (6) is $-a(a/(2(p+1)))^q H(-p^q)=0$. The magnitudes $|y_d|$ are strictly increasing with only one sign at each magnitude, proving mutual singularity. Moreover for fixed $p$,
$$
                     \log_p\|F\|_q=q/2+O_p(1)
$$
in the limiting law as $q\to\infty$, by maximizing $qd-d(d+1)/2$ and summing the remaining Gaussian tail. Hence the large-moment growth at this scale is already present in genuine diffuse first-layer fields.

## 6. Finite checks and scope

[Exact tests](code/check_codex_horizontal_boundary.py) used 775 Fourier inputs, 21,024 quotient rows, 67,600 ordered pairs of rank-two forms and 60 rational trials of the boundary formula. The 21 truncated odd moments were checked at rational tolerance. The cancellation of the infinite series is the recurrence proof in §5. No finite computation substitutes for the order of limits in (5).

As the parallel Ramsey session observed, actual independent sets are subject to an extra conditional test here. At a fixed subspace $H\le V$ of dimension $h$, the stratum $\langle r,\operatorname{im}z\rangle=H$ lies in $H\times\bigwedge^2 H$. For even $h$ it has fraction $a_h$ there. For odd $h$ one needs corank one in $H$ and a transverse row, giving fraction $(1-p^{-h})a_{h-1}$. These formulas follow from the same radical count as above. The density of an independent set on that stratum is therefore at most the dimension-$h$ independence ratio divided by the displayed fraction, by restriction to the subgroup. The same applies in every left translate. A uniform conditional density of order one on the singular strata at large $p$ would fail this additional test.
