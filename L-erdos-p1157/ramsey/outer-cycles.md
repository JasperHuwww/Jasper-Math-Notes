# Two cyclic tests from a common missing outer pair

[JOINT PROOF, provisional hand proof] Use the full half regime of [opposite cuts §1](opposite-cuts.md), with $N=o(n^3)$. Sections 1–3 do not require a vanishing reversal statistic. All asymptotic statements concern the original unmarked list. The argument couples an $X$ cycle at a symbol to a $Z$ cycle at a row. The key is to mark **two forward occurrences** at a common outer pair, then reconstruct a third occurrence in reverse order. A positive joint mass is needed, not a product law for marks conditioned on cycles.

## 1. Conditional estimate

Take the $M_0=(1/8+o(1))n^3$ loose triangles
$$
       \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad
                  F(a,b)=G(a,c)=H(b,c)=0 .
$$
Use $P_b r=t$, $T_b t=r$, $M_t r=b$ and $g=2G-1$. Use the cycle convention of [cycle bias §2](cycle-bias.md), including the transpose at a row. Both orientations have $(1/64+o(1))n^4$ ordered cycles and the arc marginals differ in total variation by $o(1)$ from the occurrence law. Given the distinguished arc $\tau$, let $q_X,q_Z$ be the probabilities of agreement between its own sign and the preceding sign. Write $I_Z^\sigma(\tau)$ for the conditional probability of all three signs equal to $\sigma$ in the row cycle. Put $I_Z=I_Z^++I_Z^-$, $\pi_Z=\mathbb E I_Z$. Use analogous notation at symbols. Zero completion counts can be assigned zero conditional probabilities.

For $[0,1]$ marks $A,B$ on occurrences define
$$
 L_A(b,c)=\sum_{\tau\mid b,c}A_\tau,\qquad
             J(A,B)=n^{-4}\sum_{b,c} L_A(b,c)L_B(b,c).
$$
For each fixed $\delta>0$ with $J(A,B)\ge\delta$, and **each** sign $\sigma$, we have
$$
 \boxed{\quad \liminf\left(
  \mathbb E A(1-q_X)+\mathbb E B(1-q_Z+I_Z^\sigma)\right)>0 .\quad} \tag{1}
$$
This holds with the input parts exchanged, using the common pair $(a,b)$ and reversing the orientations. The constants can depend on $\delta$. No estimate uniform down to vanishing $\delta$ is claimed.

## 2. A pair of cycles

Choose the above $\tau$ and
$$
       \tau'=((x,d,w),(i,b,w),(i,d,c))
$$
of joint weight $A_\tau B_{\tau'}$ with common $b,c$. At fixed $b,c$ the coordinates $s,w$ are independent indices for the two lists. Indeed $r=T_s c,t=P_b r,a=T_s t$ and $i=T_b w,d=M_c i,x=T_d w$. Require
$$
            F(i,s)=1,\qquad H(s,w)=0,\qquad g(r,w)=\sigma .       \tag{2}
$$
By [probe rectangles §1](probe-rectangles.md) **after transposition**, the remaining weight divided by $n^4$, denoted by $P_\sigma$, has positive lower limit. Explicitly apply that result with input $c$, label $b$, first position $(c,s)\mapsto r$ and probe $(w,b)\mapsto i$. Its three bits in order are $H(s,w),F(i,s),G(r,w)$. The marks are functions of $(c,b,s)$ and $(c,b,w)$. Each requirement thus uses only the permitted masks.

We discard $o(n^4)$ exceptional pairs in what follows. Set $u=P_s i$. The flip at row $i$ gives $H(b,u)=1$ from $H(s,w)=0$. Write $k=T_b u$. At $u$ the flip gives $F(k,s)=0$. Two pairs of flips give
$$
     g(a,u)=-g(i,t)=g(r,w),\qquad
     g(k,t)=-g(r,u)=g(i,c)=+1 .                                  \tag{3}
$$
For the first identity use labels $s,b$ successively. For the second use $b,s$, with the last occupancy supplied by $\tau'$. Consequently $j=M_t k$ exists and the flip at $t$ gives $F(a,j)=1$.

The two ordered cycles, with their labels in the same order, are
$$
\begin{array}{c|c|c|c}
\text{matching}&\text{cycle}&\text{labels}&\text{successive arc signs}\\ \hline
 t& k\to r\to a\to k& j,b,s& g(a,u),\ g(k,c),\ g(r,P_j a)\\
 i& u\to w\to c\to u& s,b,d& g(k,c),\ g(x,u),\ g(r,w).
\end{array}                                                       \tag{4}
$$
For example the row cycle uses $H(b,u)=H(d,w)=H(s,c)=1$. Its first arc comes from the opposite occurrence $((k,b,u),(i,s,u),(i,b,w))$. Write $U=g(k,c), V=g(r,w), W=g(x,u)$. The designated agreement on $r\to a$ in the first cycle is $U=V$, exactly the agreement on $u\to w$ in the second. The designated agreement on $w\to c$ is $W=U$. Together they force a monochrome second cycle of sign $V=\sigma$.

Here are the exceptional counts and inverse maps. Pairs with $i=r$ or $b=s$ cost $O(n^3)$ or are excluded by the holes. The free coordinates can be taken as $b,s,i,r$. The flips at $i$ and at $u$ involve $i,b,s$ or $u,b,s$ and leave at most $n$ choices of $r$. At label $s$ the angles in (3) use row pairs $(a,i)$ and $(r,i)$, leaving $b$ free. Given $s,a,i,b$ one recovers $r=T_b P_s a$. At label $b$ the pairs are $(r,i)$ and $(r,k)$, leaving $s$ free, with $i=T_s P_b k$ in the second case. For any angle at $t$ on the first cycle, the pair of rows in that matching leaves at most $n$ choices for the third. Indeed $(t,k,r,a)$ recovers $b,s$ from $r,a$, then $u=P_b k,i=T_s u,c=P_s r,w=P_b i,d=M_c i,x=T_d w$. In the second cycle $(i,u,w,c)$ gives $s,b,d$, then $r=T_s c,t=P_b r,a=T_s t,x=T_d w$. These inverses also work before the final closure and outer-hole checks in the respective matchings. Thus repeated vertices, failed flips and missing outer holes of new arcs cost $o(n^4)$ in total. In particular the maps to **each** ordered cycle are injective. Surjectivity onto cycles would require extra incidences and is not used.

Charge $U\ne V$ to the first cycle, $U=V\ne W$ to the second, and $U=V=W$ to the signed monochrome event at $\tau'$. Drop the other mark in each case. The inverses and the arc marginals give
$$
 64P_\sigma\le \mathbb E A(1-q_X)
                    +\mathbb E B(1-q_Z+I_Z^\sigma)+o(1).          \tag{5}
$$
Summing by disjoint cases before dropping signs gives the same bound on $64(P_++P_-)$ with $I_Z$ on the right, with neither loss doubled. This proves (1).

## 3. Every positive deletion fraction

Put $\bar q=(q_X+q_Z)/2$. For any $0\le D\le1$ of mass $e=\mathbb E D$, Cauchy on the $(1/2+o(1))n^2$ missing pairs gives $J(D,D)\ge e^2/32-o(1)$. Thus for $e$ bounded below by any fixed positive constant, for each orientation $L$ and each sign,
$$
  \liminf \big(2\mathbb E D(1-\bar q)+\mathbb E D I_L^\sigma\big)>0. \tag{6}
$$
In particular on a positive sublist where both agreements tend to one in mean deficit, each sign occurs on a positive mass of monochrome cycles **rooted in that sublist**, in each orientation. This holds also on every further positive sublist. For instance, for $\eta_n\downarrow0$ the mass with $\bar q>1-\eta_n$ and $\min_{L,\sigma} I_L^\sigma<\eta_n$ is $o(1)$.

For every fixed $0<\delta\le1$ there is an $\epsilon_\delta>0$ such that
$$
 \mathbb E(1-D)\bar q+(e-\delta)_+
                 \ge 1/3-\delta+\epsilon_\delta-o(1).             \tag{7}
$$
Indeed, the difference from $1/3-\delta$ is
$(\delta-e)_++\mathbb E D(1-\bar q)+(\pi_X+\pi_Z)/3+o(1)$
by rotation. Either $e<\delta/2$, or (6) applies. For $\delta>1/3$ positivity already follows by the nonnegative left side. The improvement over [opposite cuts §7](opposite-cuts.md) is the extension to small positive $\delta$ and localization of the monochrome term. If one uses the nonnegative probe loss $l_\tau$ there, each cyclic failure injects into a failed probe, whence $\mathbb E D(1-q_L)\le 2\mathbb E D l+o(1)$ for either orientation. Thus (6) works for nearly perfect original scores even without a reversal hypothesis.

With $K_+^Y=o(1)$ one may replace $\bar q$ by $Q$ throughout by [cycle bias (5)](cycle-bias.md). In particular when $\mathbb E Q\to1/3$, every fixed upper fraction of the distribution has mean bounded away from one. Its mean must still be at least $1/3-o(1)$. Equation (7) alone does not bound the upper quarter below the full mean or prove a polynomial remaining multiplicity tail.

## 4. Refinements at an occupied centre

Assume $K_+^Y=o(1)$. The two directions of a disagreement each have half its probability in conditional arc mean up to $o_{L^1}(1)$, by the equality of the two conditional sign means in [cycle bias (4)](cycle-bias.md). For $U\ne V$ in (5) we have $V=\sigma$, and for $U=V\ne W$ we have $U=\sigma$. Hence
$$
 64P_\sigma\le \tfrac12\mathbb E A(1-q_X)
               +\mathbb E B\big((1-q_Z)/2+I_Z^\sigma\big)+o(1).   \tag{8}
$$
The signs have been dropped only after assigning the failures. The same argument for one fixed sign with $A=B=D$ now costs just $\mathbb E D(1-Q)$ besides the monochrome term.

Let $d_Z(\tau)=m'_t(c)$, $d_X(\tau)=m_r(a)$ in cycle bias. For each fixed $\eta>0$ and $L=X,Z$, a near-perfect mask with $e\ge\eta$ and $\mathbb E D(1-Q)=o(1)$ satisfies
$$
             \liminf\mathbb E D(I_L-|d_L|)>0.                   \tag{9}
$$
Indeed write $s_1,s_2$ for the designated signs, $s_3$ for the remaining one. If $s_1=s_2$ then $(s_2+s_3)/2$ is the signed monochrome indicator. The conditional mean of that half sum is $d_L+o_{L^1}(1)$ by cycle bias (4), so $|I_L^+-I_L^--d_L|\le 1-q_L+o_{L^1}(1)$ in mean positive excess. Split the mask according to which signed monochrome probability is smaller. On the larger piece, (6) bounds the mass of that smaller probability away from zero. The difference in (9) is twice the smaller probability up to the integrated error on $D$. This uses the conditional means before any posterior tilt.

[DATA] [Finite checks](check_outer_cycles.py), seed 1157526, tested 512 boards, including all 16 planted choices of the four signs. Among 1,088 candidates, 304 survived the flip and arc checks. Of these 152 failed at the symbol cycle first, 76 at the row cycle second and 76 were monochrome at the row. The code checks both inverse maps and the two probe injections. The samples were designed to test the local identities, not to realize the limiting hypotheses.

## 5. Rerooting at the other adjacent arc

Keep the half regime, dropping the assumption on $K_+$. In (4) the last arc of the second cycle comes from
$$
     \lambda=((r,s,c),(i,d,c),(i,s,u)).
$$
The last cell of $\tau$ is the first of $\lambda$. Mark the two occurrences by $A_\tau,B_\lambda$ independently, and let $P'(A,B)$ count the linked cycles in (4), with these weights and denominator $n^4$, summing over both signs. The starting pair measure and its two marginals have particularly simple descriptions.

For $i\in A_s$ put $J_s(i,b)=f(i,b)h(b,P_s i)$, and define
$$
 d_{sb}=\tfrac2n\sum_{i\in A_s}J_s(i,b),\qquad
 C_s(i,r)=\mathbb E_b J_s(i,b)J_s(r,b).
$$
Here $C_s$ is a Gram kernel on **rows in the matching at $s$**. With $e=(r,s,c)$, set
$$
 J'(A,B)=n^{-4}\sum_{e\in E}
 \left(\sum_{\tau:\,\mathrm{last}=e}A_\tau\right)
 \left(\sum_{\lambda:\,\mathrm{first}=e}B_\lambda\right).
$$
For each fixed positive lower bound on $J'$ the mass $P'$ is bounded away from zero even when restricted to either prescribed sign of $V$. In addition,
$$
 \boxed{\quad
 64P'(A,1)=\mathbb E_\tau A_\tau\frac{1-d_{bs}}2+o(1),\qquad
 64P'(1,B)=\mathbb E_\lambda B_\lambda\frac{1-C_s(i,r)}2+o(1).
 \quad}                                                         \tag{10}
$$
In the second formula $s$ is the **second** label of $\lambda$, whose labels are $d,s$. In particular the loss in (5) with the weight $B_\lambda$ is now charged to $c\to u$, since $U=V$ and $V=W$ still force monochrome. The respective cycle maps are still injective. For example
$$
 64P'(A,B)\le \mathbb E A(1-q_X)+\mathbb E B(1-q_Z+I_Z)+o(1).
$$

**Proof.** At fixed $e$ the two coordinates are $b,i$. The extra conditions are precisely $F(i,b)=H(b,u)=1$ up to the negligible flips. The row flip then gives $H(s,P_b i)=0$, and $w=P_b i$ completes the row cycle by $H(b,c)=0$. Thus the remaining edges come from the reconstruction in §2. To prescribe these conditions on positive $J'$, first use the cut of $F$ at each $e$. Freeze $r$ and use position $(i,s)\mapsto u$ with test $b$. The masks depend on $i,s$ or $s,b$ or $i,b$ since $c=P_s r$. Moving glue inserts $H(b,u)=1$. Equivalently keep $H(s,P_b i)=0$ on this domain up to negligible flips. Freeze $s$ and use position $(i,b)\mapsto w$ with test $r$. The masks see $i,b$ or $r,b$ or $r,i$. This inserts either sign on $g(r,w)$.

For the first marginal fix $b,s$. The choices of $i$ before $G(i,c)=1$ are exactly the cells of the $s$ matching of type $11$ relative to $b$. Their number is $n(1-d_{bs})/8+o_{L^1(b,s)}(n)$ by [reverse words §5](../reverse-words.md). The map $\tau\mapsto c$ is injective at fixed $b,s$. The cut of $G$ halves the marked pair mass. Indeed the extra requirement $G(i,c)=1$ gives $d=M_c i$, so $\lambda$ has all three cells and its holes follow by the flips at $c,i,s$. Each bad angle for $\lambda$ leaves at most $n$ choices of $b$. This proves the first formula.

For the second marginal, given $\lambda$ the exact product to sum over $b$ before angle exclusions is
$$
                 F(r,b)(1-H(b,c))F(i,b)H(b,u).                   \tag{11}
$$
Indeed $F(r,b)(1-H(b,c))=1$ reconstructs $\tau$ by the row flip at $r$ and the remaining flips for its holes, with at most $n$ choices for $i$ per exceptional $\tau$. The other two factors are the linking conditions. Expand the four factors. The mean over $b$ of the four-sign term before the factor $1/16$ is $-C_s(i,r)$. Every nonconstant proper term is negligible in absolute occurrence mean. Any three coordinates among $i,r,u,c$ determine the fourth by the matching at $s$, so each set of at most three has bounded load relative to the uniform product. For such a product, freeze all used endpoints except one and apply the cut bound of its sign against the remaining factors in $b$, testing the sum by its sign on the unfrozen endpoint. This proves that the average of (11) is $(1-C_s(i,r))/16+o_{L^1(\lambda)}(1)$. Now use $M_0/n^3=1/8+o(1)$.

## 6. A constraint on the missing-centre endpoint

Take an ordered row cycle rooted at $\lambda$ as in §5. Its cyclic order starting at this arc is $c\to u\to w\to c$. For the root, next and previous arc define the three indicators
$$
                 F(x,s),\qquad F(r,b),\qquad F(k,d) .
$$
Each uses the cross row of the preceding arc and the terminal label of its own arc. The first is the missing-centre baseline test at $\lambda$ with probe $x=T_d w$, since $G(x,c)=0$. The other two follow by rotation. Let $p_\lambda$ be the conditional probability of the **previous** indicator given $\lambda$. The conditional probabilities in the displayed order are
$$
         \frac{1-d_{ds}}2,\qquad \frac{1-C_s(i,r)}2,\qquad p_\lambda
                    \quad\text{up to }o_{L^1(\lambda)}(1).         \tag{12}
$$
The middle one is (10). For the first one, at $d,s$ take all $x\in A_d$ of type $10$ relative to $s$, numbering $n(1-d_{ds})/8+o_{L^1(d,s)}(n)$ by expanding the two bits. Require $G(x,c)=0$, which halves the count in absolute occurrence mean by the cut of $G$ as $c$ varies injectively. Indeed $w=P_d x$ then has $G(i,w)=1$ by the flip at $d$, giving $b=M_w i$ and the required cycle by $H(s,w)=0$. All angle exclusions have the same one free coordinate bound as in §2. Divide by $n/8$ cyclic completions in mean. The last probability is deliberately left unevaluated. For every $[0,1]$ weight $B$ of positive lower mean and either sign $\sigma$, one has
$$
 \liminf\mathbb E B_\lambda\Pr\{\text{previous indicator}=1,\
            \text{next sign}=\sigma\mid\lambda\}>0.               \tag{13}
$$
To see this use §2 with its **second forward occurrence** renamed $\lambda$ and first mark one. In the notation of (4) the extra incidence is $F(r,b)$, the previous indicator at $w\to c$. The prescribed sign there is $V$, the sign on $c\to u$, which is the next arc at that occurrence. The joint mass is positive since $J(1,B)\ge J(B,B)$.

Suppose $K_-^Y=o(1)$. Each of these indicators is bounded above by its corresponding agreement up to $o(n^4)$ failures by [centre split (3)](../centre-split.md). If also $Q_*=n^{-3}\sum_\tau Q_\tau=o(1)$, the three comparisons are equalities in mean by [missing paths (2)](../missing-paths.md). Set $e_Y=\mathbb E_{s,b}d_{sb}^2$. The full arc density on label pairs $d,s$ is $1+d_{ds}+o_{L^1}(1)$ and the biases are skew in mean. Hence in the latter regime
$$
  \pi_Z=\pi_X=(1-3e_Y)/4+o(1),\quad
  p_\lambda=\tfrac12(C_s(i,r)+d_{ds})+2I_Z(\lambda)
                            +o_{L^1(\lambda)}(1).                 \tag{14}
$$
Indeed the mean agreement is $(1-e_Y)/2+o(1)$ in either orientation, and the sum of the three conditional agreements is $1+2I_Z(\lambda)$ in this orientation. In particular
$$
               \mathbb E_\lambda (C_s(i,r)+d_{ds})_-
                           \le 1-3e_Y+o(1).
$$

At the possible endpoint $e_Y\to1/3$, (13) with the next sign and (14) imply
$$
  \lim_{\epsilon\downarrow0}\limsup_n
          \Pr_\lambda\{C_s(i,r)-d_{sd}\le\epsilon\}=0 .           \tag{15}
$$
In fact take the offending sublevel sets as the second mark on a contrary sequence. The mean of $I_Z$ tends to zero, so their mass of previous indicators tends to zero, contradicting (13). Also, on a previous agreement outside the negligible monochrome event the root sign is opposite to the next sign, giving the version of (13) for the root sign at this endpoint. The same result follows with $X,Z$ interchanged. The scalar upper bound $e_Y\le1/3+o(1)$ here follows already from [centre split (9)](../centre-split.md) and its occupied bound. The extra constraint (15) is on the actual coupled Gram entry and label bias. It does not by itself rule out the endpoint.

## 7. A conditional comparison on the matching at each label

Assume the endpoint hypotheses of (15), including $K_-^Y+|Q_*|=o(1)$. Choose the cell $(i,s,u)$ uniformly from $E$. Use
$$
     \mu_s(i)=\mathbb E_b J_s(i,b)d_{sb}.
$$
For each fixed continuous nondecreasing function $\phi:[-1,1]\to\mathbb R$,
$$
  \boxed{\quad \mathbb E_{r\in A_s}\phi(C_s(i,r))
    \ \ge\ \mathbb E_d(1-J_s(i,d))\phi(d_{sd})-o(1).\quad}        \tag{16}
$$
This means the integral of the negative part of the difference tends to zero in the cell law. The first expectation uses the uniform measure on $A_s$, the second the full label measure. Clip $d_{sd}$ to $[-1,1]$ in this test, at negligible mean cost. For strictly increasing $\phi$ the difference is bounded away from zero in probability, in the iterated sense of (15). In particular
$$
    \lim_{\epsilon\downarrow0}\limsup_n
           \Pr_{(i,s,u)\in E}\{\mu_s(i)\le\epsilon\}=0 .           \tag{17}
$$

To prove this, condition the original arc $\lambda$ on its last cell $(i,s,u)$. Its marginal here differs from the uniform cell law by $o(1)$ in total variation. Indeed its possible $d$ satisfy $F(i,d)(1-H(d,u))=1$, and their number is $n/4+o(n)$ in cell mean before the negligible flips. The degree estimate uses the cut of $H$ against the rows of $F$ at each $i$, and the marginal on $(i,u)$ is bounded relative to the product. Each such $d$ recovers $c=P_d i,r=T_s c$ by the row flip. Thus the conditional mean of $\phi(d_{sd})$ is
$$
    4\mathbb E_d F(i,d)(1-H(d,u))\phi(d_{sd})+o_{L^1}(1).
$$
Remove the two linear terms by cuts at fixed $s$ using the weight $\phi(d_{sd})$ and the injection $i\mapsto u$ for the second cut. This gives the right side of (16) up to vanishing absolute mean error.

The same $\lambda$ arises by choosing $r\in A_s$ with $G(i,P_s r)=1$, giving $c=P_s r,d=M_c i$. Hence the conditional mean of the Gram test is
$$
    \frac4n\sum_{r\in A_s}G(i,P_s r)\phi(C_s(i,r))+o_{L^1}(1).
$$
Replace $G$ by $1/2$ at fixed $s$. For $\phi(x)=x^l$, expand with $l$ independent uniform labels $b_1,\ldots,b_l$. At each tuple the weight is a product of the separate row functions $\prod_j J_s(i,b_j)$ and $\prod_j J_s(r,b_j)$, so the cut estimate on $G$ works even with an additional sign depending on $i,s$ testing the error. This covers $l=0$ and all fixed polynomials. Uniform polynomial approximation gives the assertion for the fixed continuous function, using typical matching degrees for the final normalization.

Finally the actual arc difference $\phi(C_s(i,r))-\phi(d_{sd})$ has vanishing mean negative part by (15). For strictly increasing $\phi$ it has the same positive lower-tail property as in (15) by compactness. This property passes to the conditional expectations: if a positive mass of last cells had vanishing or negative conditional difference, take those cells as a mark on the arcs. Their positive mass sees a fixed positive gap except for a smaller mass, with global negative part negligible. This contradicts the marked integral. The preceding replacements preserve the conclusion. For $\phi(x)=x$ the left side is $n\mu_s(i)/(2|A_s|)$ and the right side before clipping is $-\mu_s(i)+\mathbb E_d d_{sd}$. The last summand is negligible in absolute label mean by the cut of $h$ against each row $f(j,\cdot)$, averaged over real cells $(j,s,P_s j)$. This proves (17).

The comparison in (16) tests a Gram law against a tilted column law. It does not assert that a random pair of rows is independent of the label of their actual cross. In particular it would be invalid to insert an arbitrary function of $i,r$ in the replacement of $G$ above.

[DATA] The extended [finite checker](check_outer_cycles.py) tested 9,898 expansions of (11) including the fourteen proper terms. It checks the shared-cell inverse and the third agreement in the 304 linked pairs of §2.
The same checker also verifies 20,282 finite identities for the two means in (17) and 7,821 expansions of separated powers of degrees zero through two. These checks do not test the asymptotic replacement or existence of a half-regime host.
