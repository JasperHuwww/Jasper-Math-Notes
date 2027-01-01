# Two columns from the key that produced the puncture

[PROOF, provisional, 2027-01-01 UTC] This gives a direct criterion for an actual fourth entry with the two **raw** page transitions. It uses the library argument of [pin information §§1–3](../pin-information.md) but changes the query law at the pin. In particular there is no seven-slot success term in the resulting information inequality. The transfer uses the same three-letter key twice. No conjectured independence at a physical record is needed.

## 1. Sampling and exact projections

Use a partial Latin table $T$ of density $d>0$ on three $n$-sets, and the notation of [alternating Gram §§1,4](alternating-gram.md). Write $A=J^X/n^4$ and $B=J^Y/n^4$ on the two **full parts** in this note. Put
$$
 m=\sum_{x,s}A(x,s)/n,\qquad P(x,s)=A(x,s)/(nm),\qquad
 I=I_P(X;S),\qquad r_X=\sum A^2,\quad r_Y=\sum B^2
$$
where the last sums are entrywise. Thus $m\ge d^8$, by Cauchy and the fourth-power rectangle bound on the opposite shadow. Both transitions are symmetric positive semidefinite and substochastic.

For clarity, let $E=(a,b,c)$ be uniform in $Y^3$. For $a\in Y$ write $M_a:X\to Z$ for the partial matching through $a$ and $P_E=M_c M_b^{-1}M_a$. Use the raw law
$$
       \mu_E(y)=n^{-1}\#\{p:P_Ep\text{ defined},\ (p,y,P_Ep)\in T\}.
$$
Its total mass is at most one, and $B(y,t)=n\mathbb E_E \mu_E(y)\mu_E(t)$. For the $X$ version use letters in $X$ and paths from $Y$ to $Z$.

Draw a uniform $s\in X$ independently of $E$. Use $z=P_Es$ when defined, dropping all undefined draws. Take $y$ with weight $\mu_E(y)$ and require $H(y,z)=1$, calling its actual owner $x$, so $(x,y,z)\in T$. Call this single-column measure $\pi$. Its $(x,s)$ projection is exactly $A(x,s)/n$.

Here is a direct count for that identity. Before imposing $H(y,z)=1$ the weight at $s,y,z$ is $G_7(s,y,z)/n^5$ where $G_7$ counts punctured cubes. Indeed there are the three slots of the path from $s$ and the four of the page producing $y$. Explicitly the slots can be written
$$
 (s,a,u),(j,b,u),(j,c,z),
 (p,a,v),(l,b,v),(l,c,w),(p,y,w).
$$
Read these same slots as the open path from $y$ to $z$ with row key $(p,l,j)$ through $w,c$, and the page closed by $(s,a,u)$ on the path from $a$ through $v,b$ to $u$. This is a bijection of named slots with repetitions allowed. Closing the first path by $(x,y,z)$ and summing $y,z$ gives $J^X_{xs}$ by definition. Thus $\pi$ has mass $m$.

Now **keep $E,s,z$** and make a second draw $t$ with the same weight $\mu_E(t)H(t,z)$, writing $(x',t,z)\in T$. Denote the result by $\Pi$. The two columns are conditionally iid in the unnormalized sense. In particular any restriction of the first column by an event of $\pi$-mass $\beta$, imposed on both columns with their own variables, leaves mass at least $\beta^2$. This is Cauchy over the initial probability space of $E,s$ including undefined paths with zero contribution.

The following upper bounds are simultaneous under $\Pi$:
$$
 \begin{split}
 \Pi_{xs},\ \Pi_{x's}&\le A/n,\\
 \Pi_{xyt},\ \Pi_{x'yt},\ \Pi_{syt},\ \Pi_{zyt}
          &\le B(y,t)/n^2 \quad\text{pointwise}.                 \tag{1}
 \end{split}
$$
In the first line drop the unused column. In the second, for $s$ drop the restrictions. For $z$ use injectivity of $P_E$ to bound the number of $s$ at a fixed key by one. For $x$ first determine $z$ by $x,y$ and for $x'$ by $x',t$. The remaining average is always $\mathbb E_E\mu_E(y)\mu_E(t)/n$. Dropping a column and then inserting a new key through the retained column would lose the conditional iid assertion.

## 2. A hit from a single relative sign

Let the independent query be $Q=(y,t)$ with probabilities $\nu(y,t)=B(y,t)/n$, filling the remaining mass with a constant dummy query. Set
$$
 b(s,Q)=f(s,y)f(s,t),\quad
 D(x,s)=\Pr_\nu(b(x,Q)\ne b(s,Q)),\qquad
 \eta=\sum_{x,s} A(x,s)D(x,s)/n.
$$
Write
$$
 H_B=\frac1{n^2}\sum_{z,i,k}B(y_i,y_k)
                  1_{\{f(x_i,y_k)=f(x_k,y_i)=1\}}
$$
on the actual matchings, including repeats. Define $H_*$ by the same sum restricted to records $(z,y_i,y_k)$ that occur in the support of $\Pi$. This entails $B(y_i,y_k)>0$ and $(A^2)(x_i,x_k)>0$ by (1). We have
$$
      H_*\le H_B\le S_0,\qquad H_*\le K/n+\sqrt{r_Y q_*/n^3},     \tag{2}
$$
where $q_*$ counts the ordered distinct hits in this restricted support. The first estimate uses the $Y$ shift from the first actual entry, since $H(y_k,z)=1$. For the second, the diagonal costs at most $\operatorname{tr} B/n$, and the sum of squares over all matching restrictions is at most $nr_Y$.

Conditional on $E,s$ the mass with $b(s,(y,t))=1$ is at least half the total, since it is the sum of squares of the two sign-class masses. Thus it is at least $m^2/2$ globally. On the other hand
$$
        b(x,(y,t))=f(x,t),\qquad b(x',(y,t))=f(x',y).
$$
If both align with the positive answer at $s$, the two actual crosses are present. Their total $\Pi$-mass is at most $H_*$ by (1) at $z$. Therefore, with $\tau$ the mass of disagreement between $x,s$ at the query under $\Pi/m$,
$$
                       m^2/2\le H_*+2m\tau .                       \tag{3}
$$
The second disagreement has the same mass by column exchange. The auxiliary $s$ does not need to be an actual entry at $(y,z)$ or $(t,z)$.

For every integer $j\ge1$ and $0<a\le1$, [pin information (2)](../pin-information.md) applies to $\Pi/m$ by (1), with domination constant $1/m$ and independent error $\eta/m$. In particular
$$
   m^2/2\le H_*+2j\eta+4am+
             \frac2a\left(I/j+h_2(\eta/m)\right).                 \tag{4}
$$
For a direct verification, use $j$ independent queries as a library and the word of answers under the first marginal of $P$. The entropy of this word given the library is at most $I+jh_2(\eta/m)$ by prediction from $S$ and the chain rule. Entropy increments are nonincreasing by exchangeability and conditioning. Thus the majority predictor using the word errs at an independent new query with probability at most $(I/j+h_2(\eta/m))/2$, by $h_2(p)\ge2\min(p,1-p)$. At the physical query drop endpoints of marginal below $a/n$, costing $2a$ under $\Pi/m$ by the first line of (1). The library words differ with mass at most $j\eta/m$. On equal words either predictor error is charged by the second line of (1) at cost factor $1/(am)$. This gives exactly (4).

For $d$ bounded below by $d_0>0$, take $a$ sufficiently small and $j$ a sufficiently large multiple of $1+I$ rounded up. This proves
$$
 \boxed{\quad 1\ll_{d_0} H_*+(1+I)\eta .\quad}                    \tag{5}
$$
In particular $(1+I)\eta=o(1)$ and $K=o(n)$ force $\Omega_{d_0}(n^3/r_Y)$ ordered distinct hits in the indicated joint support, hence that order of actual four-sets up to a constant. This is a test with independent raw row and column page transitions. In [pin fourth](../pin-fourth.md) the row transition instead averages a column transition transported by a matching. The two definitions need not agree.

## 3. Short missing targets without an unshifted success test

Apply (5) with $H_*\le S_0$ and $\eta\ll\sqrt v+u$ from [alternating Gram §4](alternating-gram.md), where $v=\Delta+S_0+S_1$ and $u=S_2+S_*$. Use every ordering and put $L=1+\min_X I_X$ with the information of its corresponding raw pair. For nonempty tables
$$
 \boxed{\quad
   1\ll L^2(\Delta+K/n)+rL^4 U_{11}/n^3+rL^2 U_{15}/n^3 ,
              \qquad r=\max_X r_X .\quad}                         \tag{6}
$$
For $d<1/3$ the deficit suffices. Otherwise if the right side tends to zero the estimates in [pin logarithm (3)](../pin-logarithm.md) at lengths nine through fifteen give $v=o(L^{-2})$ and $u=o(L^{-1})$, contradicting (5). In particular $U_7$ has no separate coefficient involving $D_7$. Since $I_X\le\log_2(r_X/m_X^2)$ by Jensen against uniform product measure, using only $K$ gives the same coarse logarithmic bound as [pin logarithm (2)](../pin-logarithm.md). The measured refinement can matter when $D_7$ is much larger than $r$.

One can also take $U_{11},U_{15}$ in (6) to count only missing three-owner targets actually generated by the tests of lengths $9,11$ and $13,15$ respectively, with all orientations included. This follows by the same restricted Cauchy estimates. It refers to the displayed diagram lengths, without a lower bound on minimum proof cost.

## 4. A tail estimate with both endpoints localized

Let $\mathcal R$ be any set of ordered row pairs and put
$$
       \rho_j(\mathcal R)=n^{-1}\sum_{(x,s)\in\mathcal R}
                              A(x,s)(1-D(x,s))^j.
$$
Restrict $H_*$ further to records having a common realization in $\Pi$ with **both** $(x,s),(x',s)\in\mathcal R$. Denote the result by $H_*(\mathcal R)$. For any integer $l\ge1$ and $0<a\le1$,
$$
  \boxed{\quad
   \left(\rho_l(\mathcal R)-\sqrt{a r_X}\right)_+^2
       \le 2H_*(\mathcal R)+\frac{4(1+\log_2(1/a))}{l} .\quad}     \tag{7}
$$

To prove this fix a library of $j$ independent queries. In $\pi$ keep $(x,s)\in\mathcal R$ with equal words of uniform-row frequency at least $a$. The loss from requiring this last frequency is at most $\sqrt{a r_X}$ deterministically, since the total number of pairs in common lighter words is at most $a n^2$. The expected remaining mass is at least $(\rho_j(\mathcal R)-\sqrt{a r_X})_+$. Impose this same single-column test on both columns of $\Pi$. The expected mass is at least the square of the preceding bound, by conditional independence given $E,s$ and the library, then Jensen.

As in [pin collisions §1](../pin-collisions.md), choose one uniform representative for each word. Predict both answers using the representative $w$ of the word at $s$. Conditional on $E,s$, library and representatives, the prediction $f(w,y)f(w,t)$ is positive on at least half the retained mass. It is the same prediction one would use at $x$ and $x'$ because of the word tests. By (1), dropping other restrictions, each prediction failure costs at most the independent uniform-row error $E_j$ on words of frequency at least $a$. This gives the bound in (7) with $j$ instead of $l$ on the left and $4E_j$ in place of its last term on the right.

For completeness $\sum_{j<l}E_j\le1+\log_2(1/a)$. If a word splits into relative sizes $p,1-p$ with $p\le1/2$, the mean representative error $2p(1-p)$ is at most the mean increment of negative log frequency clipped at one, namely $p-(1-p)\log_2(1-p)$ for $p>0$, and zero for $p=0$. Along a row the unclipped increments before the last heavy parent telescope to at most $\log_2(1/a)$, and the final clipped increment costs at most one. Average the fixed-$j$ bound over $0\le j<l$ and use monotonicity of $\rho_j$. This proves (7).

For $0<\epsilon\le1/2$ take $\mathcal R=\{D\le\epsilon\}$, $l=\lfloor1/\epsilon\rfloor$ and $a=((1+r_X)l^2)^{-1}$. Then
$$
       \beta^2\ll H_*(\mathcal R)
                 +\epsilon\log((2+r_X)/\epsilon),
       \qquad \beta=n^{-1}\sum_{\mathcal R} A(x,s).               \tag{8}
$$
Indeed $(1-\epsilon)^l\ge1/4$. At $\epsilon=0$ we have $\beta^2\le2H_*(\mathcal R)$ by limits. A fixed positive $\beta$ at $\epsilon=o(1/\log(2+r_X))$ and $K=o(n)$ gives $\Omega_\beta(n^3/r_Y)$ hits with a common low-error mediator $s$ on the original key, by (2). In these hits the two actual rows also have $D(x,x')\le 2\epsilon$ by the triangle inequality. If $S_0=o(1)$ then the mass of this lower tail vanishes, with no smallness requirement on $S_7,S_1,S_2,S_*$ or $\Delta$. The square on $\beta$ arises before truncating the library errors.

There is also a dimension version. With all words retained, $j=l$ fixed, the same proof gives $\rho_l(\mathcal R)^2\le 2H_*(\mathcal R)+4E_l$. Apply [pin shattering (2)](../pin-shattering.md) to get
$$
    \rho_l(\mathcal R)^2\le 2H_*(\mathcal R)
          +\frac8{l+1}\mathbb E d_b+8b\,2^{l+1},                 \tag{9}
$$
where $d_b$ is the dimension of the words of uniform-row frequency at least $b$ on $l+1$ iid queries, with $b=0$ denoting the support. In particular with $\beta$ fixed, $H_*=o(1)$ and $\epsilon\to0$, use $l=\min(\lfloor1/\epsilon\rfloor,\lfloor(\log_2 n)/2\rfloor)$, $b=\beta^2 2^{-l-1}/512$. Then $\rho_l\ge\beta/4$ and $\mathbb E d_b\gg_\beta l$. With probability bounded below a positive fraction of the queries are shattered, each pattern occurring on $\Omega_\beta(\sqrt n)$ rows. They can be taken on disjoint physical column pairs, since dummy and diagonal queries are constant and the collision probability across distinct draws is $O(l^2/n)$ by the marginal bounds. This result is for the raw pair law.

## 5. Scope

Equations (3), (7) and (9) only use the single-column projection $\pi_{xs}=A/n$, the two-column bounds (1), and the shared-key iid property. For example take any random partial injection $P_E:X\to Z$ and subprobability $\mu_E$ on columns and define $A=n\pi_{xs}$ by the one-column sampling rule, $B=n\mathbb E\mu_E\mu_E^\top$. Equations (7) and (9) then apply without symmetry of $A$ if $n^{-1}\sum B\le1$, using the resulting independent distances. The entropy argument in (4) uses equal marginals of $P$. The numerical hit and collision costs for general $B$ require their actual traces, square sums and coordinate marginals. The raw page construction verifies all of them simultaneously. Nothing here proves $\eta(1+I)$ small in a general partial Latin table.

## 6. Many assignments of eleven extra entries at a real hit

[PROOF, provisional] Suppose the **actual double hits** have $\Pi$-mass at least a constant $\gamma>0$ and $K=o(n)$. This holds under the hypotheses after (5), using (3) with the actual mass in place of its upper bound. Repeats have mass at most $K/n$ by (1). The following also applies if a retained subfamily of genuine hits (with additional conditions on the full records) already has this mass.

There are $\Omega_\gamma(n^3/r_Y)$ ordered distinct hits, each with $\Omega_\gamma(n^3)$ assignments of the following eleven entries, simple on their indicated vertices and meeting the four-entry hit only in $y,t,z$. For a fixed hit one can choose $\Omega_\gamma(n/(1+K)^2)$ assignments pairwise vertex-disjoint outside the hit. The latter bound is useful, for example, at $K=o(\sqrt n)$.

To specify the diagram, take the three input letters $s,p,p'$ through the same key $E=(a,b,c)$, with the three slots of a path on input $i$ written
$$
          (i,a,u_i),\quad (j_i,b,u_i),\quad (j_i,c,w_i).
$$
Here $w_s=z$. Add the two closures $(p,y,w_p)$ and $(p',t,w_{p'})$. The hit has owners $(x,y,z),(x',t,z)$ and crosses $(x,t,\omega),(x',y,\omega')$. We permit $\omega=\omega'$ inside the hit. Each initial choice $(a,b,c,s,p,p')$ has weight $n^{-6}$ before requirements. This accounts for both multiplicities in $\mu_E(y)\mu_E(t)$.

Write $H_y(E)=n\mu_E(y)$. Discard draws with $H_y(E)$ or $H_t(E)$ above $J=8(1+K)/\gamma$. The loss is at most $2K/J$ since $\mathbb E_E n^{-1}\sum_y H_y(E)^2=K$. We verify that all additional vertex collisions cost $o(1)$.

* Drop equal letters within the key or equal initial inputs, at cost $O(1/n)$. For different paths, fixing the key and one input determines at most one other input for equality of any two corresponding-part positions, by partial injectivity. On a single path $i=j_i$ forces $a=b$, and $u_i=w_i$ forces $b=c$. Thus all twelve $X,Z$ positions are distinct within their parts except at cost $O(1/n)$.
* Drop $y=t$, at cost at most $K/n$. Equality of a closure letter to $a$ or $c$ forces a repeated path position. Equality to $b$ costs at most $1/n$ per closure. For instance given $a,b,p$, the entry at $(p,b)$ fixes $w_p$ and then $(j_p,w_p)$ determines at most one $c$.
* For fixed $E,p,p'$ the map from $s$ to $z$ is injective and so are the maps to $x$ and $x'$ on definition. This excludes their coincidences with either closed path's $X$ positions at cost $O(1/n)$. Neither equals $j_s$ since this would identify a closure letter with $c$. The events $x=s$ or $x'=s$ cost at most $2K/n$ by the first line of (1). The two owners have different rows since $y\ne t$.
* Neither extra cross label equals $z$. The maps from $s$ to $\omega,\omega'$ at fixed $E,p,p'$ are partial injections as well, so collisions with the closed paths' labels cost $O(1/n)$. For $\omega=u_s$ fix $E,s,p$. The required column $t$ is determined by $x,u_s$. At most $J$ retained choices of $p'$ give that column. The reversed case fixes $E,s,p'$ first. This costs $2J/n=o(1)$.

A positive mass remains. Discard triples $(z,y,t)$ with fewer than $\gamma n^3/8$ retained assignments, losing at most $\gamma/8$. By (1) their individual masses are bounded by $B(y,t)/n^2$, whose squared sum over all triples is $r_Y/n^3$. Cauchy on the remaining support proves the claimed count. Each triple determines its actual hit. For any one fixed hit, prescribing a key letter leaves at most $n^2$ keys. Prescribing a position of the open path also leaves at most $n^2$ keys. Indeed $j_s$ fixes $c$ from $z$, $u_s$ and $c$ fix $b$ via $j_s$, and $s$ and the first two letters fix $c$. For each key there is at most one $s$ and at most $J^2$ choices of closures. Prescribing a position of a closed path fixes its input via $y$ or $t$ if needed, or one can count rectangles directly. In the $XZ$ rectangle with closure letter $y$, fixing $p$ or $w_p$ leaves $j_p,u_p$ free, fixing $j_p$ leaves $p,u_p$ free and fixing $u_p$ leaves $p,j_p$ free. These choices determine all three key letters. Hence there are at most $n^2 J$ assignments in this case. Each fixed internal vertex therefore conflicts with $O(n^2 J^2)$ assignments, over the bounded list of positions. Greedy choice gives the asserted disjoint sublist.

All multiplicity claims concern this specified diagram. They allow a six-vertex hit. They do not prove that the four-entry criterion applies to every dense table.

## 7. Exact checks

[Sampling checks](check_shared_pin.py) reconstruct the row pair counts from rectangles separately from the path enumeration. The 544 tables in three orientations give 105,100 defined paths on nonempty keys, 41,520 projected two-column records, 70,447 projection atoms and 6,528 common-library checks with varied restrictions. [Extension checks](check_shared_arms.py) use a full Latin table of order ten and a partial table of order eleven. Of 565,936 tested assignments after initial restrictions, 3,592 were internally simple with the required intersection. In 2,830 of these the core used exactly seven vertices. The tests include position loads and the possibility of six-vertex cores. No test establishes an asymptotic premise, a priority claim or an unrestricted BES statement.

## 8. Robust simultaneous packings, with one possible common row

[PROOF, provisional, 2027-01-01 UTC] We strengthen §6. Assume as there a constant $\gamma>0$ of actual $\Pi$-hit mass, possibly on a specified subset of the full assignments, with $K=o(n)$. Put $R=1+K$ and $D_7=1+n^{-7}\sum G_7^2\le R$ as in [transported rank](../transported-rank.md). The following conclusions hold **after any deletion of at most $c_\gamma n^2$ original entries** for a sufficiently small fixed $c_\gamma>0$. We continue to use the original measures.

There are $\Omega_\gamma(n^3/r_Y)$ ordered distinct hits, each with a list of $\Omega_\gamma(n^3)$ surviving simple eleven-entry assignments. For each such hit we can obtain the following packings.

1. At least $c_\gamma n/R$ assignments have no intersection outside the core except possibly between their initial rows $s$. All eleven extra entries are pairwise disjoint as sets of **edges** across assignments. In particular removing the first slot $(s,a,u_s)$ leaves ten-entry diagrams vertex-disjoint off the core.
2. There are $\Omega_\gamma(n/(R D_7))$ assignments vertex-disjoint off the core. This improves the unconditional bound of §6 when the punctured concentration is smaller.
3. For any $1\le L\le c_\gamma n/R$ we can either choose $L$ assignments vertex-disjoint outside the core, or at least $c_\gamma n/(RL)$ with exactly one further vertex common to all, the initial $s$, and no other intersections off the core. In particular we can find $\Omega_\gamma(\sqrt{n/R})$ assignments with either intersection pattern.

For an integer $1\le b\le c_\gamma n/R$, we can select $\Omega_\gamma(n/b)$ hits with mutually disjoint entire used vertex sets across hits, each with $b$ assignments of type 1. We may instead demand type 2 for $b\le c_\gamma n/(RD_7)$, or a common intersection pattern per hit as in type 3 for $b\le c_\gamma\sqrt{n/R}$. The constants can be decreased for the different assertions.

**Proof.** Each of the fifteen entry slots has individual entry probability at most $1/n^2$ in the unconditioned denominator. For the three paths, fix the key letter in the specified slot, then for any other key letters its starting input is determined by the prescribed edge. For a closure fix the input and final value. With $a,b$ fixed, the letter $c$ is determined. For the four hit slots use (1) on an actual row and a column, summing out the other column using the row or column sums of $B$. Each vertex has probability at most $1/n$ in any one position by summing incident entries. Consequently arbitrary forbidden sets of $\delta n^2$ edges and $\delta n$ vertices together cost at most $60\delta$ in mass, by a union bound over the slots.

In §6 increase $J$ to $32R/\gamma$ and also exclude $G_7(s,y,z)>32D_7 n^2/\gamma$. This latter loss is at most $\gamma/32$ by the second moment and the domination by the one-column law before the closure requirement. Apply the remaining exclusions of §6. Positive mass remains, uniformly even with the two forbidden sets above if $\delta$ is small enough. Retain the hit triples with at least $\gamma n^3/8$ assignments and use the same Cauchy argument for the count.

Fix such a hit and its $y,t,z$. For a fixed position other than $s$ and a prescribed vertex there are at most $n^2 J$ retained assignments.

* For either closed path this is the rectangle count at the end of §6.
* Any prescribed key letter fixes one edge **label** of the rectangle through $y$. There are at most $n^2$ such rectangles. Indeed fixing $a$ leaves $p,j_p$ to choose, fixing $b$ also leaves $p,j_p$, and fixing $c$ leaves $p,u_p$. In each case $p,y$ give $w_p$ and the remaining positions follow by pair uniqueness. The other closure has at most $J$ choices, and $z$ fixes the open input given the key. A prescribed $j_s$ fixes $c$ from $z$, with the same bound.
* With $u_s,z$ prescribed, there are at most $n$ choices of $(b,c)$ by choosing $j_s$. For fixed $b,c,y$ the rectangle through $y$ has at most $n$ choices, since $p$ determines $w_p$, then $j_p$ through $c$, then $u_p$ through $b$ and finally $a$. The second closure again costs at most $J$.

For a prescribed $s$ the count is at most $J G_7(s,y,z)\ll_\gamma n^2 R D_7$, since the first closure and the open path form precisely that punctured cube. This is the one place we use the punctured cutoff.

In the greedy construction for type 1 one must also exclude collisions where an old $s$ occurs in another position of a new assignment, or conversely. To avoid a large load in the latter direction, partition $X$ into two sets by independent fair bits and keep only assignments with $s$ in the first and all other internal row positions in the second. The six internal rows are distinct, so some partition retains at least $2^{-6}$ of the list. The remaining thirteen positions cost $O(n^2 J)$ lost assignments per choice by the preceding bounds. Each added edge contains one of these positions. This proves type 1. For type 2 greedy choice with all positions charged suffices. For type 3 group the type 1 list by $s$. If there are $L$ different values take representatives, and otherwise take a largest class.

For the simultaneous version, after each choice forbid the vertices of the whole new family, at most $7+14b$ vertices. Until the union has size $\delta n$ the same argument still applies, since the total loss was computed on the original denominator and the bound is uniform over forbidden sets. This proves all the claims. It remains open here whether the possible common row can always be eliminated for $K=o(n)$ without the extra concentration condition.

[DATA] [Load checker](check_arm_loads.py) tests all assignments including coincidences on six finite Latin tables after the displayed closure cap. It covers 199,355 assignments, 2,520 entry bounds, 74,912 ordinary position bounds and 6,036 punctured bounds.
