# An exact finite optimization for the three crossed pivots

[PROOF, provisional hand proof. Independent review requested.] Use [paired centres](paired-centres.md) and its coordinate conventions. The model keeps the three conserved parameters coupled. It does not impose a common maximizing subset of the horizontal graph. No box inverse or asymptotic removal theorem enters the identification for **crossed** probabilities.

## 1. Statement

Fix odd $m$ divisible by three. We consider the family of groups of class at most two with $\exp G'\mid m$, with no bound on $\exp G$. Denote the supremum of limiting marked densities with all three crossed probabilities vanishing by $\Gamma_3(m)$ as in [ring charts §1](ring-charts.md).

Write $V_k=(\mathbb Z/m)^k$, $Z_k=\bigwedge^2 V_k$ over $\mathbb Z/m$, $H_k=3Z_k$ and let $P_k$ be the primitive graph on $V_k\times Z_k$. Its edges have row difference nonzero modulo every prime dividing $m$, and the centre changes from $z$ at $r$ to $z+r\wedge s$ at $s$. Its degree is $D_k=m^k\prod_{p\mid m}(1-p^{-k})$.

For an odd multiple $n$ of $m$ supported on the primes of $m$ take the following finite experiment.

* Draw independent uniform $u,v\in Q=(\mathbb Z/n)^k$. Put $w=-u-v$. The three tags $t_C,t_A,t_B$ are $u,v,w$, respectively. The common row is
$$
                          r=u+2v=v-w\pmod m .
$$
* Independently draw $(z_C,z_A,z_B)$ uniformly from
$$
         \mathcal Z_k=\{z_C\equiv z_A\equiv z_B\pmod {H_k},
                               \quad z_C+4z_A+4z_B=0\}.
$$
* At each pivot $d$ and each tag $t$ choose an independent set $I_d(t)$ in $P_k$. The value $G_{k,n}$ is the maximum over these choices of
$$
        \mathbb E\,1_{I_C(u)}(r,z_C)
                      1_{I_A(v)}(r,z_A)1_{I_B(w)}(r,z_B).           \tag{1}
$$

The row is uniform conditional on **any one** tag. The other two tags are not independent given that tag. Let $G_k=\sup_{s\ge1}G_{k,m^s}$. The results are
$$
          \boxed{\quad \Gamma_3(m)=\inf_{k\ge1}G_k
                                    =\lim_{k\to\infty}G_k.\quad}    \tag{2}
$$
In fact for every single table in the family and every $0\le f\le1$,
$$
            \mathbb E f\le G_k+\sum_{d=C,A,B}
                                \sqrt{D_k\mathcal C_d(f)/2}.         \tag{3}
$$
For each fixed $k$ a finite precision depending only on $m,k,\epsilon$ approximates $G_k$ within $\epsilon$ (§5). No rate in $k$ for the convergence in (2) is asserted.

## 2. A table attaining the finite mean with small crossed counts

Use the group with projected row module $(\mathbb Z/(3n))^k$ and centre $Z_k$ with the exterior pairing on the reduced projected rows. Write $i,j$ for the projected coordinates of $A,B^{-1}$. The three conserved sums and common row from paired centres §2 are
$$
              q_C=i+j,\qquad q_A=i-2j,\qquad q_B=j-2i,\qquad
                                 r_*=i-j .
$$
The three $q$ have the same residue modulo three. Condition on this residue with a fixed vector representative $f_0\in\{0,1,2\}^k$. Use
$$
           q_C=f_0+3u,\qquad q_A=f_0+3v,\qquad q_B=-2f_0+3w.
$$
Here $u,v$ are independent uniform on $Q$ and $w=-u-v$. Indeed $j=u-v\bmod n$ and $i=f_0+2u+v\bmod n$, with a uniform choice among $3^k$ lifts satisfying $i+j=q_C$ modulo $3n$. Thus $r_*=f_0+u+2v\bmod m$. Replace $u,w$ by $u+f_0,w-f_0$ in (1). This gives exactly the desired row and each new tag still depends only on its own $q_d$. The residue need not be discarded. The aligned centre triple is uniform on $\mathcal Z_k$ and independent of all projected coordinates by paired centres (2)–(3).

Mark the product in (1) with these tags. Along a crossed step at pivot $d$ its tag stays fixed, and the normalized horizontal pair reduces to the $P_k$ law except for nonprimitive increments. Thus each crossed probability is at most $\sum_{p\mid m}p^{-k}$. In particular $\Gamma_3(m)\ge\limsup_k G_k$. Reduction of tags gives $G_{k,n_1}\le G_{k,n_2}$ whenever $n_1\mid n_2$ in the permitted range. It follows that allowing all such $n$ in the supremum gives the same answer.

## 3. Retain the full conserved sum and reduce only the row

Use the usual horizontal cover on the Sylow components supported on the primes of $m$. Let $V$ be its projected abelian group, $Z$ its centre coordinate killed by $m$, with alternating pairing $B$. The remaining direct factor is abelian and can be kept as additional projected inputs. The map to the original table is a surjective group homomorphism in each entry, preserving uniform means and each crossed count. Put $V_0=V/mV$. For a table cell use the parameters $q_d$ in §2, common row $i-j$ now reduced to $V_0$, and aligned $z_d$ for this cover. Include the sum of the two pivot inputs on the additional abelian factor in its conserved parameter. Denote the full state at $d$ by $Y_d=(q_d,\bar r,z_d)$, suppressing that extra conserved parameter in the notation. Write $p_d(Y_d)=\mathbb E(f\mid Y_d)$.

At each pivot the crossed probability is exactly the mean of
$$
        p_d(q,\bar r,z)\,p_d(q,\bar s,z+B(\bar r,\bar s))           \tag{4}
$$
over independent uniform $q,\bar r,\bar s,z$ including the extra conserved sum in $q$. Indeed paired centres §2 gives the horizontal walk at the full row after an affine automorphism at fixed conserved sum. The two unused central lifts are independent at its two ends, by the independent starting input and central step. The full two rows are independent uniform at fixed sum. The pairing factors through $V_0$ in both entries, so the two discarded row lifts are still independent after conditioning on the displayed states. In the extra abelian factor take the first input as row, uniform and resampled independently at fixed sum, including at the prime two. This explains why one can discard those rows but must not reduce $q$ in (4).

## 4. Pullback and deletion at every tag

Choose $n=m^s$ large enough to kill $V$. Draw independent uniform $i_0,j_0\in V$ and independent uniform inputs on the abelian remainder. Let $q_{d,0}$ be the corresponding sums. Put $\beta=i_0-j_0$ and use the same letter for its image in $V_0$. Independently choose a homomorphism $\ell:Q\to V$ with uniform independent column images. Its reduction $L:V_k\to V_0$ induces $D:Z_k\to Z$ by $D(r\wedge s)=B(Lr,Ls)$. Independently choose a triple $b_d$ uniformly from the target centre law, defined as for $\mathcal Z_k$ with $Z$ in place of $Z_k$.

At tag $t$ map a source horizontal vertex $(r,z)$ to
$$
      q'_d=q_{d,0}+3\ell t,\qquad
      r'=\beta+Lr,\qquad
      z'_d=b_d+Dz+B(\beta,Lr)+c_d(t),                              \tag{5}
$$
leaving the additional sum at its sampled value. The corrections, with all arguments of $L$ reduced modulo $m$, are
$$
        c_C(u)=-9B(\beta,Lu),\qquad
        c_A(v)=-\tfrac92 B(\beta,Lv),\qquad c_B(w)=0 .
$$
They lie in $3Z$. For any given source data in (1), the three images in (5) are the states of a common uniform target cell. For the projected inputs take
$$
               i=i_0+\ell(2u+v),\qquad j=j_0+\ell(u-v).
$$
They give all three $q'_d$ and the same reduced $r'$. The $D z_d$ agree modulo $3Z$ and satisfy the required linear relation. The contribution $9B(\beta,Lr)$ cancels exactly against $c_C+4c_A+4c_B$. Thus the new central triple is a translate of the uniform law by a member of its underlying subgroup, independent of the projected data. Complete it by a uniform choice of the original central inputs in its fibre. This produces the stated uniform cell even conditional on $\ell$ and the source data.

At a fixed tag every source primitive edge has the target law in (4). In fact (5) is a left horizontal translation after the induced map, so preserves the change of centre. The reduced row difference is uniform by the unit ideal property of a primitive increment. At this pivot the original $q_{d,0}$ and $\beta$ are independent uniform in $V$ before reduction since the corresponding two-by-two matrix has unit determinant or determinant $\pm2$. Thus the translated start and sum are independent uniform also given $\ell$. The centre is uniform by $b_d$. No constraint on the other two tags is imposed in this edge calculation.

At each tag separately pull back $p_d$ by (5), and for each edge delete an endpoint of smaller weight, with a fixed tie rule. The survivors give a permissible $I_d(t)$. Conditional on a single tag, its vertex in (1) is uniform, so summing the charge for every deleted vertex at least once gives
$$
        \mathbb E\big[p_d(Y_d)^2 1_{\rm deleted\ at\ }d\big]
                              \le D_k\mathcal C_d(f)/2.             \tag{6}
$$
Here the event refers to the tested vertex, and the average also includes all random parameters. No union bound over the number of tags appears.

To charge the loss in $f$ using (6), one must justify the conditioning even though the deletion uses the whole pullback at that tag. Fix the source data and $\ell$. The pullback at that tag is determined by the image of the distinguished vertex. Indeed $q'_d$ is known, $r'-Lr$ gives the reduced $\beta$, and $z'_d-Dz-B(\beta,Lr)$ gives the total centre offset. These determine (5) at all other vertices of that tag. Thus the deletion event is a function of $Y_d$ after this fixing. The target cell still has its full uniform law, so on this event $f$ can be replaced **in expectation** by $p_d(Y_d)$. Cauchy and (6) bound the cost by the corresponding square root in (3). Outside the three deletions use $f\le1$. For any chosen pullback the surviving product in (1) has mean at most $G_{k,n}$. This proves (3). Together with §2 it proves (2). The $G_k$ are nonincreasing also directly: restrict tags by appending zeros, then translate by independent uniform tag offsets summing to zero, with the corresponding row and centre translations as in (5), using coordinate inclusions. The row offset is the first tag offset plus twice the second. These translations keep each fixed tag pair uniform and every primitive edge primitive.

## 5. A finite bound on the tag precision

Fix $k,m$ and $0<\epsilon<1$. There is an explicit $s_*$ with
$$
                     G_k\le G_{k,m^{s_*}}+\epsilon .                \tag{7}
$$
In particular this procedure approximates the inner supremum, even when the target group exponent is unbounded. It need not be computationally practical.

Fix a strategy at arbitrary admissible $n$. On $P=mQ$, consider the functions of the high part of the last tag
$$
           b\longmapsto 1_{I_B(b_0+b)}(r,z)
$$
for each residue representative $b_0\bmod m$ and every vertex $(r,z)$ of $P_k$. Take the union $\mathcal F$ of characters on $P$ having Fourier magnitude above $\epsilon/4$ in one of these functions. Parseval gives
$$
           |\mathcal F|\le N=\left\lceil
                      16m^{2k}|Z_k|/\epsilon^2\right\rceil .
$$
Let $M=\lceil 16\pi k m/\epsilon\rceil$. By pigeonholing the vectors of fractional phases of $\chi(jm e_i)$ in $M$ bins per coordinate, for $0\le j\le M^{kN}$, there is $1\le h\le M^{kN}$ such that all $\chi(hm e_i)$ are within $2\pi/M$ of one. Write $hm=n_0 d_0$ where $n_0$ is its full part supported on the primes of $m$. Then $m\mid n_0$ and $d_0$ is a unit modulo $m$. Multiply $d_0$ by a positive inverse modulo $m$ of size at most $m$, to get $d\equiv1\bmod m$. Thus for $J=n_0d$,
$$
        |1-\chi(Ja)|\le 4\pi k m/M\le\epsilon/4
                      \qquad(a\in\{0,1,2\}^k,\ \chi\in\mathcal F).
                                                                    \tag{8}
$$

For tags on $(\mathbb Z/n_0)^k$ use canonical integer representatives and send each tag $t$ to $dt+b_d$ in $Q$ before looking up its independent set, with $b_C,b_A$ independent uniform in $P$ and $b_B=-b_C-b_A$. Choose these offsets globally per strategy. The row at which the selected sets are evaluated is unchanged modulo $m$. The three target tags sum to $Ja$ where $a\in\{0,1,2\}^k$ is the vector of carries for the three source representatives. The first two target tags are independent uniform on their prescribed residue classes under the offset randomization.

Fix the source tags and the centre triple. The gain or loss relative to correcting the final tag by $-Ja$ is the change in a convolution of two bounded functions on $P$ tested against the last bounded function. The convolution has Fourier $\ell^1$ norm at most one by Cauchy and Parseval. The Fourier $\ell^\infty$ norm of the last function minus its translate is at most $\epsilon/2$ by (8) on the listed characters and by the threshold on the others. All fixed shifts of the cosets only multiply coefficients by phases. After correction the average is the original strategy's mean, since the low residues of the first two tags are independent uniform. Thus some fixed offsets achieve at least that mean minus $\epsilon/2$ at $n_0$. Taking $s_*$ with
$$
                         2^{s_*}\ge m M^{kN}
$$
ensures $n_0\mid m^{s_*}$. This proves (7) by reduction of tags. It is essential that one controls only the large Fourier modes of the **last lookup at fixed vertex**, rather than trying to preserve the entire assignment of sets.

## 6. Consequences for the actual four-position problem

One always has $G_k\le S_{3,k}(m)$ in [finite crossed loss](finite-crossed-loss.md). Indeed condition on the tags and the common centre residue and apply the absolute Fourier cube estimate of [three centres (5)](three-centres.md). For each pivot the row is uniform given its own tag, so after averaging the resulting single-set functional is at most $S_{3,k}(m)$.

Assume the analytic inputs of [paired four](paired-four.md) and [mixed four](mixed-four.md) where applicable. If $\sigma$ is any common relative upper cap for ordinary tests on marks with three vanishing four-position counts, [horizontal factorization §1](../horizontal-factorization.md) gives $\mathcal C_d(f)\le2(\sigma-\mathbb E f)+o(1)$ for each pivot. Thus (3) gives
$$
     \Delta_3(m)\le\sigma-
           \left(\frac{2s_k}{\sqrt{9D_k+4s_k}+3\sqrt{D_k}}\right)^2,
      \qquad s_k=(\sigma-G_k)_+ .                                  \tag{9}
$$
One may use $G_{k,m^{s_*}}+\epsilon$ in place of $G_k$. In particular at $\sigma=L_m$ this yields a finite certificate for every strict loss from the two-pivot threshold, given the value of the cap. More precisely strict loss in the crossed problem gives a witness by (2) and (7), and conversely (9) gives strict loss in the actual problem from any such witness. This is not a proof of equality $\Gamma_3(m)=\Delta_3(m)$ below the two-pivot cap.

## 7. Literal integer tags

Let $J_{k,B}$ consist of the data in (1) with $u,v$ in the integer box $[0,B)^k$, $w=-u-v$ as integers, and unchanged row reduction and centre law. Join two data by a $d$-edge if their tags at $d$ agree and their $(r,z_d)$ form a primitive horizontal edge. Projecting an independent set to each tag gives independent sets there. Conversely the intersection of the three preimages is independent. Thus the independence fraction $g_{k,B}$ is exactly the box version of (1). We have
$$
                         \lim_{B\to\infty}g_{k,B}=G_k .             \tag{10}
$$
Pull back periodic strategies to see the lower bound. For the upper bound put $n=4mB$ and extend the three lookup tables by empty sets on unused tags in $(\mathbb Z/n)^k$. Negative third tags are embedded modulo $n$. The value on that torus is exactly $\rho^2 g_{k,B}$ where $\rho=(B/n)^k$. The proof in §5 from an arbitrary strategy to a small $n_0$ uses only $m\mid n$ for the **source of the lookup tables**. Use it at error $\epsilon\rho^2$. The resulting $J=n_0d$ is bounded independently of $B$. For the strategy transferred to $n_0$ to have nonzero value, in each of the first two tags the random high offset must belong modulo $n$ to $[-J,B)^k$. Each such event has probability at most $\rho+O_{m,k,\epsilon}(1/B)$ by counting multiples of $m$, and they are independent. At any offsets the new value is at most $G_k$. Hence
$$
       \rho^2(g_{k,B}-\epsilon)\le(\rho+O_{m,k,\epsilon}(1/B))^2G_k .
$$
This proves (10). Keeping the probability of nonempty lookups avoids a loss exponential in $k$.

Each vertex now has literal projected inputs $i=2u+v,\ j=u-v$, with $q_C=3u,\ q_A=3v,\ q_B=3w$. Its central input pair can be any preimage of the triple by paired centres (2). The row $r=i-j$ in the horizontal label is still reduced modulo $m$.

## 8. Uniform edge mass at fixed excess

Fix $\eta>0$. For every sufficiently large fixed $k$, and then sufficiently large $B$ depending on $k$, there are three symmetric substochastic kernels $P_d$ on the uniform vertices of $J_{k,B}$, supported on $d$-edges, such that
$$
 \mathbb E F\ge\Gamma_3(m)+\eta,\quad 0\le F\le1
       \quad\Longrightarrow\quad
            \tfrac13\sum_d\langle F,P_d F\rangle\ge c(m,\eta)>0 .   \tag{11}
$$
At each vertex and each prime $p\mid m$, the mass of increments $s-r$ reducing into a prescribed subspace of dimension $j$ is at most $p^{j-k}$ per kernel.

Write $\pi_t$ for the row law given a tag at the relevant pivot. At $C,A$ this tends to uniform for fixed $k$ as $B\to\infty$. At $B$ as pivot, conditional on the third tag, $v$ is uniform on a product of integer intervals. Outside probability $o(1)$ all lengths are at least $\sqrt B$, by counting the two ends of the sum distribution. Since $r=v-w$, on good tags at every pivot we have $m^k\pi_t=1+o(1)$ uniformly. On bad tags use the zero kernel. Otherwise choose $s$ uniformly modulo $m$, reject nonprimitive increments and accept the others with probability $\min(1,\pi_t(s)/\pi_t(r))$. Resample a uniform completion at the same tag with row $s$ and centre $z_d+r\wedge s$ at this pivot. The centre coordinate is uniform independent of the tags. Detailed balance and the subspace bound follow immediately.

Choose a fixed small test $J_{h,b}$ with $g_{h,b}<\Gamma_3(m)+\eta/4$ by (2),(10). Let $M$ be its total number of labelled edges, taken positive in the nonvacuous case. For each of its tags pull back the conditional mean
$$
         p_d(t,r,z)=\mathbb E(F\mid t_d=t,r,z_d=z)
$$
on the big box, setting it zero off the support. Use (5) with $u'=u_0+\ell u,\ v'=v_0+\ell v$, $w'=-u'-v'$, independent uniform offsets $u_0,v_0$ in the big integer box, and an integer matrix $\ell$ with independent entries uniform in $[0,m)$. Here $\beta=u_0+2v_0\bmod m$, $L=\ell\bmod m$, and the target pairing is the exterior product. Use exactly the three centre corrections in (5) and independent uniform aligned target offsets as there. Out-of-box sampled cells count as zero. For any one test vertex even conditional on $\ell$ the image law differs in total variation from uniform by $O_{h,b,k,m}(1/B)$, allowing a cemetery value. Indeed the shifts of both box coordinates are bounded and the centre triple is uniform.

For a fixed test edge at $d$, the first state conditional on $\ell$ can therefore be replaced by a uniform vertex's state at cost $o_B(1)$ for fixed $k$. The other tested state has the same tag and horizontal increment $L(s-r)$, which is uniform after this replacement by primitivity. Excluding bad tags and accounting for rejection, the expected product of the two pulled-back weights is at most
$$
       \langle F,P_d F\rangle+\sum_{p\mid m}p^{-k}+o_B(1).
$$
Delete the smaller endpoint at each labelled edge. The survivors in the small box are independent. Given $\ell$ and the test vertex, deletion at one pivot is determined by its image state there, as in §4. In particular $r'-Lr$ recovers $\beta$, and all edges tested against it at this pivot use the same tag. The total variation replacement applies to this event too. Thus the expected $F$ lost to each edge is at most twice the square root of the displayed bound plus $o_B(1)$, by the smaller-weight charge. This yields
$$
 \mathbb E F\le g_{h,b}+2M
   \sqrt{\sum_d\langle F,P_d F\rangle+\sum_{p\mid m}p^{-k}+o_B(1)}
       +o_B(1).
$$
Taking first $k$ sufficiently large and then $B$ proves (11), with the constant independent of both. The distinction between fixed $h,b$ and arbitrarily large $k$ allows the incident directions to be thinned later.

## 9. An infimum of finite upper certificates

For **every** $h\le k$ and $b\ge1$ we have $G_{k,n}\le g_{h,b}$. Send integer test tags to the first $h$ coordinates modulo $n$, plus independent uniform offsets for the first two tags and the negative sum for the third. For horizontal labels use (5) with $L$ the coordinate inclusion, $\beta$ the first offset plus twice the second modulo $m$, and independent uniform aligned centre offsets. The corrections in (5) are evaluated on the unshifted test tags. Every test vertex has the exact uniform target law. Primitive edges stay primitive under inclusion and retain their pivot tags and centre change. Pulling back the chosen strategy now gives an independent subset in the small box, of expected density the target value. This proves the assertion. Consequently
$$
                  \Gamma_3(m)=\inf_{h,b\ge1}g_{h,b}.                \tag{12}
$$
This infimum requires no effective bound on the high tag precision. It does not supply a rate of convergence to the limiting constant. The same proof allows any probability weights on the finite test vertices.

[Checker](check_tagged_pivots.py), seed 11571174, verified 315,900 scalar lifts, 10,800 horizontal edges with image-state reconstruction and 93,312 convolution comparisons at one-coordinate carries. Omitting the centre corrections failed 1,729 tests. The uncorrected and corrected convolution values differed in 43,100 tests. The Fourier magnitude comparisons use floating point with additive tolerance $10^{-8}$ before normalization. The lift, point-state and averaged carry identities use integer arithmetic.
