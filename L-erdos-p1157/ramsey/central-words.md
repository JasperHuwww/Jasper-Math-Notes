# Arbitrary label readings in groups of class two

[PROOF mod abelian removal for odd derived order. CONDITIONAL for the full even case.] This complements [adaptive words](../adaptive-words.md) by permitting the entire actual group label, with no bound on its derived image. The setting here is restricted to groups of class at most two. The central correction is tested at the desired cell before changing either input.

## 1. Unconditional word conclusion for odd derived order

Let $G$ be a finite group with $Z=G'\subseteq Z(G)$ and $|Z|$ odd. Fix $\delta>0$ and finitely many pairs $(u_j,v_j)$ of words in $d$ letters. On $G^2$ first allow a mark determined by the two projections to $V=G/Z$ and the **whole** label $xy^{-1}$. These are exactly the marks invariant under simultaneous right translations by $Z$. In addition, after these readings, allow the bounded number of adaptive homomorphism tests of [adaptive words §1](../adaptive-words.md). Thus at each round one may read both inputs in a target having a subgroup of index at most $C$ whose derived order is at most $C$, with unrestricted exponents. The tests may vary with all preceding values, including the actual label.

For every such mark $E$ of density at least $\delta$,
$$
        \Pr_{x,y,\mathbf g}\{(x u_j(\mathbf g),y v_j(\mathbf g))
                               \in E\ \text{for all }j\}\ge c>0,     \tag{1}
$$
where all starts and directions are independent uniform on $G$. The bound depends only on the list, density and protocol bounds. In particular at every fixed number of colours whose classes satisfy the hypothesis one gets $\Omega(|G|^3)$ monochromatic four-sets of cells on at most seven points at this pivot. Take the four word pairs $(1,1),(g,1),(1,g),(g,g)$, discard $g=1$ and divide by at most four. The word conclusion also covers every pattern of powers of arbitrary fixed length. If the exponent of $G$ is bounded, the list may cover the two entire generated cosets, since collecting the $d$ powers and the $\binom d2$ central commutator powers modulo the exponent gives a bounded list.

The argument includes a local condition on successful cells only, in §5. It does not impose a common quotient at different slots. No claim is made for arbitrary marks.

## 2. Additive coordinates retaining genuine labels

For now allow either parity. Write $p:G\to V$. Use additive notation in $Z,V$. The commutator $[a,b]=aba^{-1}b^{-1}$ descends to an alternating biadditive map on $V$. Fix any biadditive $B:V\times V\to Z$ with
$$
                 B(pa,pb)-B(pb,pa)=[a,b].
$$
For odd derived order take $B=[\, ,\,]/2$. In general decompose $V$ into cyclic groups and keep the commutator on the strictly upper triangular pairs of cyclic generators, taking zero elsewhere. The generator orders annihilate the corresponding commutators, so this is well-defined.

Define $a+b$ to be the original product $ab$ translated by $-B(pa,pb)$ in the centre. This is commutative by construction, and associativity follows on expanding the two bracketings by biadditivity. The identity is unchanged and each translation is bijective, by first solving for the projection and then the central component. This gives an abelian group $A$ on the same set, possibly a nonsplit extension of $V$ by $Z$. In additive coordinates the original group law is
$$
                         ab=a+b+B(pa,pb).                          \tag{2}
$$
For $r\in V$ define $J_r(a)=a+B(pa,r)$. This is both an additive and an original group automorphism, with inverse $J_{-r}$, because its correction is central and its projection is unchanged.

Set $z=xy^{-1}$ in the original group, and use addition in $A$ for the differences
$$
                      t_i=x g_i y^{-1}-z .
$$
Given $x,y$, the $t_i$ are independent uniform. Indeed
$t_i=J_{pz}(x g_i x^{-1})$. Hence for **every** word $w$, using the original group law on the $t_i$,
$$
                 x w(\mathbf g)y^{-1}=z+w(\mathbf t).
$$
Multiplying by $y$ on the right gives $xw(\mathbf g)=x+J_{py}(w(\mathbf t))$. In particular the true label of the $j$th pair is
$$
                z+w_j(\mathbf t),\qquad w_j=u_j v_j^{-1}.          \tag{3}
$$
The starts $(x,z)$ are independent uniform. In the invariant case the mark is a function of $(px,z)$ and its additive shifts at the slots are precisely $(p u_j(\mathbf t),w_j(\mathbf t))$.

## 3. Separately affine shifts

Let $D,T$ be finite abelian groups. Suppose finitely many maps $P_j:T^d\to D$ vanish at the all-zero tuple, and are affine homomorphisms separately in each argument. If $S\subseteq D$ has density at least $\eta>0$, then
$$
             \Pr_{a,\mathbf t}\{\forall j,\ a+P_j(\mathbf t)\in S\}
                        \ge c(\eta,d,\#j)>0.                       \tag{4}
$$
For $d=1$ this is the homomorphism counting lemma in [adaptive fibres §2](adaptive-fibres.md), using [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6). For larger $d$, first set the last variable to zero and apply induction. For a positive proportion of choices of the preceding variables, the common intersection of all the resulting translates of $S$ has density bounded below. Use this intersection as the new set. In the last variable apply the linear case to all the shifts minus their values at zero for the fixed preceding tuple. This gives the required hits. No uniformity of a parameter is assumed after conditioning.

Under (2), a group word is the sum of its exponent terms, terms $B(pt_i,pt_k)$ with $i\ne k$ with integer coefficients, and terms $\binom{e_i}{2} B(pt_i,pt_i)$ where $e_i$ is the exponent sum of $i$. To see the diagonal coefficient, (2) gives $a^{-1}=-a+B(pa,pa)$ and $a^e=e a+\binom{e}{2}B(pa,pa)$ for every integer $e$. Evaluate with all letters but one set to the identity. When $B$ is alternating all words are therefore separately affine. This proves (1) without further readings, by (3) and (4). In either parity the same argument works for invariant marks if all exponents of every $w_j$ lie in $\{0,1\}$. This last test misses the negative exponent in a common-step square.

## 4. A conditional input with a precise scope

[CONDITIONAL] Consider the one-block degree-two assertion of [Polynomial density Hales–Jewett, proposed Theorem 1.1, p. 25](https://hexagonmath.org/pdf/2612.02600v1#page=25). The [title page](https://hexagonmath.org/pdf/2612.02600v1#page=1) identifies the proof as AI-generated and explicitly unreviewed. We checked the statement and the implication here. We have not audited the 511-page proof.

This assertion would extend (4) to the maps used here even with diagonal terms present. To check it, let $T$ now be the entire parameter group (a product is allowed). Write $P_j(t)=L_j(t)+D_j(t,t)$ with $L_j$ additive and $D_j$ biadditive. Include a zero map indexed by 0. Take the alphabet of indices including 0 at both degrees. Draw independent uniform $t_1,\ldots,t_n\in T$ and an independent uniform start $a$. Map an array with singleton letters $i_r$ and ordered pair letters $k_{rs}$ to
$$
                   a+\sum_r L_{i_r}(t_r)+\sum_{r,s}D_{k_{rs}}(t_r,t_s).
$$
With probability at least $\eta/2$ its preimage of $S$ has density at least $\eta/2$. Fix $n$ sufficiently large in the proposed assertion. A successful line with block $I$ gives all $a'+P_j(\sum_{r\in I}t_r)$ by using letter $j$ at both degrees. For each fixed line the zero completion $a'$ is uniform independent of all $t_r$ and $\sum_{r\in I}t_r$ is uniform since $I$ is nonempty. Sum over the bounded list of lines before conditioning on success. This proves the claimed implication, including a uniform count.

Consequently (1) would hold for invariant marks at **every** finite class-two group, and the same method would cover ordinary progressions of any fixed length there by using marks depending only on the label. Directly in the binary setting of [quadratic planes](quadratic-planes.md), even the two-letter square assertion alone would imply limiting avoidance density zero by reading the weak upper triangle including the diagonal, followed by [central squares §5](central-squares.md). The independent $7/25$ bound does not use this proposed theorem.

## 5. Locally allowed central corrections

Suppose a subset $E_0\subseteq E$ of density at least $\delta$ has the following property. For every $P=(x,y)\in E_0$ fix subgroups $H_P\le V$ and $K_P\le Z$ with
$$
 [V:H_P]\le I,\qquad
 |\{B(h,h')+K_P:h,h'\in H_P\}|\le D,\qquad
                 (xk,yk)\in E\quad(k\in K_P).                     \tag{5}
$$
No index bound on $K_P$ is required. Then (1) follows if $B$ is alternating, and conditionally via §4 for general $B$. In particular an arbitrary bounded-index subgroup of $Z$ chosen separately at each successful point is allowed in both versions.

Fix an auxiliary reference $r\in V$ and work on abelian coordinates
$$
                      X=J_{-r}(x),\qquad z=xy^{-1}.
$$
Given $r$ the coordinates are independent uniform. At a slot use the **ideal** point with coordinates
$$
                      X+u_j(\mathbf t),\qquad z+w_j(\mathbf t).
$$
By §2 the actual point differs by precisely the simultaneous central translation
$$
                      B(pu_j(\mathbf t),py-r).                     \tag{6}
$$
Indeed the correction on the first input in additive coordinates is $J_{py}(u_j(\mathbf t))-J_r(u_j(\mathbf t))$, and the label is exact. The ideal point has second projection $py+pv_j(\mathbf t)$.

To force (6) to be in the local $K_P$, take two additional lists $S_i,T_i$ of independent uniform elements of $V$, $1\le i\le d$. Require at the base point $P$ that $P\in E_0$ and $py-r,S_i,T_i\in H_P$ for all $i$. For some fixed $r$ this has density at least $\delta I^{-(2d+1)}$ in the extended space, by averaging first over $r$ with the original point fixed. At each successful point choose once and for all a numbering of the at most $D$ values in (5). Colour the extended point by the numbers of
$$
                 B(S_i,py-r),\qquad B(S_i,T_k)\pmod {K_P}
                         \quad(1\le i,k\le d).
$$
One colour class has density at least $\delta I^{-(2d+1)}D^{-d-d^2}$.

Apply (4), or its conditional version in §4, on the full extended space to this colour class. At each ideal slot include **all** the auxiliary shifts
$$
              S_i\mapsto S_i+\epsilon_i pt_i,\qquad
              T_i\mapsto T_i+\epsilon'_i pt_i,\qquad
                      \epsilon_i,\epsilon'_i\in\{0,1\}.
$$
They are linear and independent of the choice of the reference. At each fixed slot the ideal point $P_j$ is unchanged by these toggles. The numbering, $H_{P_j}$ and $K_{P_j}$ are consequently the same throughout that comparison. Taking the two differences and the mixed difference yields, modulo $K_{P_j}$,
$$
   B(pt_i,py+pv_j(\mathbf t)-r)=0,\qquad
   B(pt_i,pt_k)=0\quad\text{for all }i,k.
$$
This includes $i=k$ by the use of two auxiliary lists. Since $p v_j(\mathbf t)$ and $p u_j(\mathbf t)$ are sums of the $pt_i$ with integer coefficients, (6) belongs to $K_{P_j}$ as required. All actual slots lie in $E$. Integrating out the auxiliary lists leaves (1) under the original sampling law. No comparison of local numbers at two distinct ideal points was needed.

Finally, under the odd hypothesis of §1, fix a successful point and all the tests $\rho:G\to F$ along its actual transcript. Let $K_P$ be the intersection in $Z$ of their kernels. A simultaneous translation by $K_P$ preserves the first information and hence the whole transcript inductively. Take $H_P$ the projection of the intersection of the inverse images of the indicated bounded-index subgroups $L_\rho\le F$. For $s$ tests, its index is at most $C^s$. For $h,h'\in H_P$ choose lifts in this intersection. The image of their commutator in each target belongs to $L_\rho'$. Taking its unique half in the odd derived group uses a fixed integer power and retains this membership. Therefore the values of $B(h,h')$ modulo $K_P$ number at most $C^s$. This proves (5) and finishes §1. For the triangular choice of $B$ in even order a small image of commutators on a subgroup need not bound the individual ordered contributions by this proof.


## 6. Finite tests

[DATA] [Checker](check_central_words.py), seed 11571019. The twelve models use central coordinates modulo $2,3,4,5,6,9$, with and without carries from the first quotient coordinate into the centre. This includes nonsplit additive groups. The script checked 1,586 complete direction bijections and 86,400 slot laws, with 24,230 nonzero central corrections. It also checked the exact defect of separate affinity. The defect was nonzero 4,413 times, all in the even models. Among 7,000 two-direction tests with local central quotient, 258 passed all the auxiliary equalities and every such correction vanished in the quotient. Testing only the two first differences at the shifted second projection, without controlling the bilinear terms on pairs of directions, would give 868 false positives in the latter necessary-condition test. These are finite checks of the algebra, not of removal or the external proposal.

## 7. Polynomial tests for the allowed correction

[PROOF mod abelian removal for odd derived order, provisional. CONDITIONAL via §4 for general $B$.] We can replace the subgroups $K_P$ of §5 by polynomial tests. No degree bound in the argument below is required to be smaller than a residual characteristic.

Use the notation of (5). For every $P=(x_P,y_P)\in E_0$ allow its own subgroup $H_P\le V$ of index at most $I$ and its own map
$$
       \Phi_P: Z\longrightarrow M_P,\qquad
                  \deg_{\Delta}\Phi_P\le l,\quad l\ge1 .
$$
Here $M_P$ is an abelian group with a translation-invariant metric. The degree means that every $(l+1)$-fold additive difference vanishes identically. Fix $\tau>0$. Assume

* $\operatorname{dist}(\Phi_P(k),\Phi_P(0))\le\tau$ implies $(x_P k,y_P k)\in E$.
* On the set $\{B(h,h'):h,h'\in H_P\}$ the values of $\Phi_P$ can be divided into at most $D$ classes of diameter at most $\tau/2^{2l}$.

Then (1) holds with the further fixed bounds $I,D,l$. This includes §5 via a discrete quotient. It also permits bounded lists of finite-valued or circle-valued polynomial tests of arbitrary rank, the latter with fixed tolerance. Selection may depend on the *whole ideal point*. The maps need not agree at different points of a single orbit.

We give the finite-difference details. A polynomial $Q$ of degree at most $m-1$ on an abelian group satisfies, for completely arbitrary $R_1,\dots,R_m$,
$$
            Q(0)=\sum_{\varnothing\ne L\subseteq[m]}
                       (-1)^{|L|+1} Q\left(\sum_{i\in L}R_i\right). \tag{7}
$$
This is its mixed difference at zero. In particular there is no nondegeneracy assumption on the subset sums.

Also, composing a degree-$l$ map with a map of degree at most two gives degree at most $2l$. On any cube of $2l+1$ increments, the inner map at vertex $L$ has the form $z_0+\sum_{\varnothing\ne J\subseteq L,\ |J|\le2} z_J$ by inclusion-exclusion. Expand the translation acting on the outer function as the product of $1+\Delta_{z_J}$. Any term with more than $l$ differences vanishes. Each remaining term involves at most $2l$ of the increments and cancels in the alternating sum over $L$. This proves the assertion even for nonsplit domains and torsion targets.

Use the same reference $r$ and coordinates $(X,z)$ as in §5. For a fixed point $P$ and slot $j$, let $U_j,V_j:V^d\to V$ be the exponent maps of the two words. Define, with variable $a\in V^d$,
$$
         Q_{P,j}(a)=\Phi_P\big(B(U_j(a),p y_P-r-V_j(a))\big).
$$
This has degree at most $m=2l$. At the ideal slot $P=P_j$ and for the actual tuple $h=(pt_i)_{i=1}^d$, its argument inside $\Phi_P$ is exactly (6).

Include $m$ independent uniform auxiliary variables $R_i\in V^d$. At a point $P\in E_0$ require $p y_P-r\in H_P$ and $R_i\in H_P^d$. As before, some fixed reference $r$ gives density at least $\delta I^{-(1+md)}$. Record the class of $Q_{P,j}(\sum_{i\in L}R_i)$ for all slots $j$ and all nonempty subsets $L\subseteq[m]$. Both arguments of $B$ belong to $H_P$. One fixed code occurs with density at least this last lower bound divided by $D^{\#j\,(2^m-1)}$.

Apply (4), or its conditional version, to that code class. For each ideal slot include an unchanged auxiliary list and the $m$ shifts changing just one $R_i$ to $R_i+h$. These additional shifts are additive in the parameters. At the same ideal point $P_j$ and for each nonempty $L$, toggle a member of $L$. Thus $\Delta_h Q_{P_j,j}$ has distance at most $\tau/2^m$ from zero at each nonempty subset sum. Its degree is at most $m-1$. Formula (7) and the triangle inequality give distance less than $\tau$ from zero at the origin. Consequently (6) is allowed, proving (1).

In the finite-valued case with discrete metric take $\tau<1$. In particular over a fixed odd prime field and at any fixed number of colours, the colour on a central orbit may be an arbitrary function of boundedly many polynomial values of bounded degree in the simultaneous central coordinate, with the polynomials chosen anew on every orbit. Use $H_P=V$ and translate the polynomials by the coordinate at $P$ to define $\Phi_P$. This includes quadratic forms of unbounded rank. For example in products of Heisenberg groups over $\mathbb F_3$, one may use the sum of squares of the central row coordinates. No affine flat of codimension bounded independently of the number of factors has constant value for this polynomial: its direction would be totally isotropic for a nonsingular polar form, hence of dimension at most half the ambient dimension. Thus a test requiring an entire bounded-index coset of translations of constant value would miss this example.

