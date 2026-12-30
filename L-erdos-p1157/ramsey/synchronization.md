# Synchronizing two possible column products

[PROOF, provisional hand argument] Assume the one-colour half regime and $K_3^Y=o(1)$. Write $A_b=\{p:F(p,b)=1\}$, $B_b=\{t:H(b,t)=1\}$, $i_b(t)$ for the row at $b,t$, and $M_t$ for the partial matching from rows to columns. In bits let $U_b=1-F(\cdot,b)$, $V_b=1-H(b,\cdot)$, $D=1-G$. Thus $f_b=(-1)^{U_b}$, $g=(-1)^D$. Use the following additional hypotheses.

1. Active agreement holds as in [three reversals (7)](../three-reversals.md). On a uniform triangle $(a,s,t),(i,b,t),(i,s,c)$ with all outer pairs absent and an independent uniform $p$, apart from $o(1)$ mass,
$$
                 F(p,b)=1\ \Longrightarrow\ 
                      g(p,c)=g(a,L(p,b)).                        \tag{1}
$$
2. At a uniform $XY$ hole $a,b$, resample the triangle twice independently, obtaining $c,c'$. In mean normalized Hamming distance,
$$
                   \min\{d(g_c g_{c'},1),d(g_c g_{c'},f_b)\}=o(1). \tag{2}
$$
As usual discard holes of fewer than $n/8$ choices. They have proportion $o(1)$ since the number of choices is $n/4+o_{L^1}(n)$. Hypothesis (2) follows from (1) if the first partner bound of [two preimages](two-preimages.md) holds with $L D(g)=o(1)$. In fact, for any fixed positive distance threshold, a positive mass violating (2) can be trimmed to have $O(L)$ possible $b$ per pair $c,c'$ as in §3 there. Hence the columns are asymptotically orthogonal in that law and agree on the active half, giving the second alternative. There is no need for $L\Delta_Y=o(1)$ here.

## 1. Synchronization over common inputs

For $t\in B_b$ write $i=i_b(t)$. At a hole $a,b$ with $G(a,t)=1$ put
$$
                  c_a(t)=L(i,M_t a).
$$
This gives a triangle as above except on $o(n^3)$ choices by the ordinary flips. On each fixed $b,t$ the resulting map is injective. Its range differs by $o(n)$ in mean from the set of holes $c\notin B_b$ with $G(i,c)=1$. Indeed for such $c$, take $s$ with $L(i,s)=c$. The flip at $i$ gives $H(s,t)=1$, so define $a=M_t^{-1}s$. The other two flips give $F(a,b)=G(a,c)=0$. An offending angle determines the triangle. For fixed $b,a$ and for fixed $b,c$ the number of choices of $t$ is $n/4+o(n)$ in mean over the respective holes, by the cut bounds and this parametrization on both sides.

For two such holes $a,p$ at the same $b,t$ we have
$$
                         g(p,c_a(t))=-g(a,c_p(t))                 \tag{3}
$$
up to $o(n^4)$ choices. This is the proof of [three reversals §7.2 (14)](../three-reversals.md), prior to using small dispersion. In detail let $d=M_t a,\ e=M_t p$ and suppose $F(a,e)=1$, the other order being symmetric. Put $v=L(a,e)$. The angle at $e$ gives $g(a,c_p(t))=-g(i,v)$. The triangle $(p,e,t),(a,d,t),(a,e,v)$ at the hole $p,d$ tested by $(i,d,c_a(t))$ gives $g(p,c_a(t))=g(i,v)$ by (1). Each bad original flip costs at most $n$ choices of the remaining index, and this last triangle with its test specifies the matching triple. This uses (1) at all columns, even if $b$ is later restricted.

For $t,t'\in B_b$ put
$$
               I_{btt'}=\{a\notin A_b:G(a,t)=G(a,t')=1\}.
$$
Its size is $n/8+o_{L^1}(n)$ over these triples. For three letters in $B_b$ the analogous intersection has size $n/16+o_{L^1}(n)$. For unrestricted uniform indices this follows by testing one cut estimate at a time against the previous intersection, with the remaining index free. Restriction to $B_b$ costs a bounded factor in the joint law. Invalid triangles can be discarded in these experiments, since additional letters or rows each cost at most $n$ choices.

On $I_{btt'}$, define $\sigma_a(t,t')\in\{0,1\}$ by choosing the closer of $1,f_b$ to $g_{c_a(t)}g_{c_a(t')}$, with arbitrary ties or undefined choices. Then
$$
                   g(p,c_a(t))g(p,c_a(t'))=f_b(p)^{\sigma_a(t,t')}
                                                                    \tag{4}
$$
outside $o(n^5)$ choices of $b,t,t',a,p$ with $p$ free. Indeed the counting law on $b,a,t,t'$ is dominated up to negligible mass by the two-triangle law of (2) at scale $n^4$. Require now $p$ also in $I_{btt'}$. By (3) at both letters, the left side in (4) is unchanged on interchanging $p,a$. Since both are holes, $\sigma_a(t,t')=\sigma_p(t,t')$ apart from $o(n^5)$ choices. Thus for all but $o(n^4)$ choices of $b,t,t',a$ the bit equals a common symmetric majority $\sigma_b(t,t')$. This uses the typical linear size of $I_{btt'}$ and the elementary bound of minority proportion by disagreement probability.

For typical $b,t,t',t''$, choose $a$ incident to all three in the hole set. Multiplying the three instances of (4) cancels the left sides. More precisely, require $p\notin A_b$ and count over $a,p$. The errors above lift by at most $n$ choices per extra letter. The available sizes are typically $n/16+o(n)$ and $n/2+o(n)$, respectively. It follows that
$$
     \sigma_b(t,t')+\sigma_b(t',t'')+\sigma_b(t'',t)=0
                      \pmod 2
$$
except for $o(n^4)$ of the quadruples. Choose a reference letter in each typical $B_b$ minimizing the number of failures as third letter and put $\lambda_b(t)$ equal to the bit to that reference. We have
$$
                    \sigma_b(t,t')=\lambda_b(t)+\lambda_b(t')
                      \pmod 2                                     \tag{5}
$$
apart from $o(n^3)$ choices. Columns of degree below $n/4$ can use arbitrary choices at negligible total cost.

Consequently there are sign vectors $w_{ab}$ at the holes such that
$$
               g_c(p)=w_{ab}(p) f_b(p)^{\lambda_b(t)}             \tag{6}
$$
for all but $o(n^4)$ triangles with free row $p$. Take coordinatewise majorities of the adjusted sign over $t$ at $a,b$, since (4)–(5) imply vanishing average disagreement of two independent choices. Unlike an arbitrary choice between the two signs at each hole, the bit $\lambda_b(t)$ is attached to the **actual edge** $(i,b,t)$.

By [five reversals §4](../five-reversals.md), the mean distance between resampled columns has positive liminf. Hence for some fixed $\rho>0$ the set $J$ of $b$ with both $B_{b,l}=\{t\in B_b:\lambda_b(t)=l\}$ of size at least $\rho n$ has size at least $\rho n$ for large $n$. Indeed the number of ordered $b,a,t,t'$ with different bits and $b$ outside $J$ is at most $2\rho n^4$, and each record carries at most $O(n^{-4})$ weight on eligible holes. Pairs with the same bit have vanishing total contribution by (6).

## 2. Two permutations and an action on sign columns

For $b\in J$ and each $l=0,1$ there is a permutation $\Phi_{b,l}:X\to Z$ extending the actual matching at $b$ with
$$
      g(p,\Phi_{b,l} a)=w_{ab}(p) f_b(p)^l\quad(a\notin A_b)       \tag{7}
$$
apart from $o(n^3)$ choices of $b,a,p$. Indeed use the occurrences $a\mapsto c_a(t)$ for $t\in B_{b,l}$ on the holes, giving each occurrence weight $2/|B_{b,l}|$. For the row sums, the number of $t$ in this set having $G(a,t)=1$ is $|B_{b,l}|/2+o(n)$ in mean over $a,b$ by the cut bound on $G$, since $B_{b,l}$ is fixed at given $b$. For the column sums use the same test with $\{i_b(t):t\in B_{b,l}\}$ against $c$, by the range computation in §1. Thus the row and column sums have total absolute errors $o(n^2)$ from one. Delete pairs failing (7) in more than a slowly vanishing proportion of $p$ using (6). The deleted mass is $o(n^2)$. Trim excess mass in rows and columns, losing $o(n^2)$ again. The bipartite matching theorem gives a matching at least as large as the remaining weight at each $b$. Complete on the holes arbitrarily, losing only $o(n^2)$ entries in all. This proves (7).

Both permutations satisfy
$$
             f_b(a)g(p,\Phi_{b,l}a)=-f_b(p)g(a,\Phi_{b,l}p)        \tag{8}
$$
outside $o(n^3)$ triples. For two actual entries this is the original flip. For a hole and an actual entry use (1) and (6) on a triangle at the hole, then (7), noting $f_b=1$ at the test row. For two holes use (3) and (6), as the sign adjustments coincide at both holes. This gives $w_{ab}(p)=-w_{pb}(a)$ up to negligible error, which also gives (8) by (7). To descend from the samples to all triples, a typical hole admits $n/4+o(n)$ letters, and two typical holes at a common $b$ have $n/8+o(n)$ common letters by cut counting with $b,a,p$ free. An exceptional use of (6) with a test row costs no additional factor since the triangle and the test determine the triple with its common letter.

Define two permutations
$$
           R_b=\Phi_{b,1}\Phi_{b,0}^{-1},\qquad
           S_b=\Phi_{b,1}^{-1}\Phi_{b,0}.
$$
They fix $B_b$ and $A_b$ pointwise, respectively. In bits all additions below are modulo two. For $b\in J$,
$$
      D(x,R_b c)=D(S_b x,c)=D(x,c)+U_b(x)V_b(c)                 \tag{9}
$$
outside $o(n^3)$ triples. The first formula follows from (7) at the same input of both permutations, with the actual cells unchanged. For the second formula apply (8) with $a=\Phi_{b,l}^{-1}z$ and the same free $p$ for both $l$. This gives
$$
       g(\Phi_{b,l}^{-1}z,\Phi_{b,l}p)=-h(b,z)f_b(p)g(p,z).
$$
Thus the two rows at these two different columns agree. Apply the first formula of (9) to the row $\Phi_{b,1}^{-1}z$ and column $\Phi_{b,0}p$ to transfer the second test to $\Phi_{b,0}p$. The extra bit is $V_b(z)U_b(p)$ as required. All changes of variables are permutations at each $b$, so they preserve the relevant error bounds.

In particular $(S_b,R_b)$ preserves $D$ up to vanishing mean error. Applying (9) twice on the same side returns to the original row or column **in sign distance**, with no assertion of equality of vertices.

## 3. Comparing two indices

There are bits $\kappa_{bd}$ on $J^2$ such that
$$
 \begin{split}
   U_b(S_d x)&=U_b(x)+\kappa_{bd}U_d(x),\\
   V_d(R_b c)&=V_d(c)+\kappa_{bd}V_b(c)
 \end{split}                                                       \tag{10}
$$
outside $o(n^3)$ tests on each line. Evaluate $D(S_d x,R_b c)$ in both orders by (9). The inputs are still uniform given the two indices, so
$$
     (U_b(S_d x)+U_b(x))V_b(c)
         =U_d(x)(V_d(R_b c)+V_d(c))
$$
outside $o(n^4)$ choices. The two differences vanish off $U_d=1$ and $V_b=1$ respectively since the permutations fix the corresponding active sets. On the product of those two hole sets, each typically of size $(1/2+o(1))n$, the two individual bits agree in probability for independent inputs. Use the majority of the first as common bit.

This argument establishes (9)–(10) under (1)–(2) and the original $K_3^Y=o(1)$ assumption. It does not show that the two permutations coincide, that all $\kappa$ vanish, or that the remaining case is realizable.

## 4. A symmetric comparison at a fresh matching

Take $y\in J$ and fix $P_y=\Phi_{y,0}$. Define bits $W_y(x,p)$ by
$$
          (-1)^{W_y(x,p)}= f_y(p)g(x,P_y p),
     \qquad B_{b,y}(p)=V_b(P_y p).
$$
Here $B_{b,y}$ denotes a bit function, as distinct from the sets $B_{b,l}$ indexed by the two bit values in §1. Equation (8) says $W_y(x,p)+W_y(p,x)=1$ outside $o(n^3)$ triples. By (9), in the counting law on $b,y,x,p$,
$$
 \begin{split}
       W_y(S_b x,p)+W_y(x,p)&=U_b(x) B_{b,y}(p),\\
       W_y(x,S_b p)+W_y(x,p)&=U_b(p) B_{b,y}(x)
 \end{split}                                                       \tag{11}
$$
apart from $o(n^4)$ choices. The first is a change of variables at a permutation, the second uses skew twice on diffuse triples.

For $b,d,y\in J$ there are symmetric bits $C_y(b,d)=C_y(d,b)$ such that
$$
             B_{b,y}(S_d p)+B_{b,y}(p)=C_y(b,d)U_d(p)             \tag{12}
$$
outside $o(n^4)$ tests. Indeed expand $W_y(S_b x,S_d p)$ in two orders using (11). The two free inputs are independently permuted at fixed indices. This gives
$$
 U_b(x)\big(B_{b,y}(S_d p)+B_{b,y}(p)\big)
      =U_d(p)\big(B_{d,y}(S_b x)+B_{d,y}(x)\big)
$$
outside $o(n^5)$ choices. The two differences vanish off $U_d=1$ and $U_b=1$ respectively, and their majorities on those sets agree at almost all index triples by conditional independence, exactly as for (10). Choose one common bit for the two orders. Only **distinct independent formal positions** for $b,d$ will be used. There is no claim of control on the $b=d$ diagonal.

## 5. Endpoints of every fixed number of moves are concentrated

For a uniform $x$ and $k\ge1$ independent uniform letters $b_1,\ldots,b_k$ from $J$ set
$$
          x_0=x,\quad x_j=S_{b_j} x_{j-1},\qquad
          \pi_x(p)=\Pr(x_k=p\mid x_0=x).
$$
For each fixed $k$,
$$
    \lim_{\lambda\downarrow0}\limsup_n
        \Pr_{x,\,p\sim\pi_x}\big(n\Delta_Y\,\pi_x(p)\le\lambda\big)=0.
                                                                    \tag{13}
$$
In particular for each fixed $\epsilon>0$ the joint mass is at least $1-\epsilon$ on sets of at most $O_{\epsilon,k}(n\Delta_Y)=o(n)$ possible endpoints per root for all sufficiently large $n$. The same statement holds on $Z$ using $R_b$. Transpose the square and invert the two permutations in (8) to see this, or use (9) on its other side with the transposed signed skew matrices. For the latter, in the transposed square the move of the row input is $R_b$.

**Proof.** From the same $x$ sample three independent paths of length $k$, independently of a fresh uniform $y\in J$. Denote their endpoints by $p_1,p_2,p_3$. In path $i$ write the letters as $b_{ir}$ and the activation bits as $a_{ir}=U_{b_{ir}}(x_{i,r-1})$. On the event $F(p_j,y)=1$ for every $j$, the product of the six off-diagonal signs of $W_y$ at the endpoints is $+1$ apart from $o(1)$ unconditioned mass. This assertion makes **no** diffuseness assumption on pairs of endpoints.

To prove it, along path $i$ test (9) at the column $P_y p_j$ for $j\ne i$. On activity this is the actual column matched at $y$, so given the paths any prescribed value costs at most $1/|J|$ as $y$ varies. The pre-step row and fresh letter have diffuse joint law since every $S_b$ is a permutation. Thus (9) applies even with the common root. Summing gives
$$
 W_y(p_i,p_j)=W_y(x,p_j)+\sum_r a_{ir}B_{b_{ir},y}(p_j).
$$
In the sum over all $i\ne j$ the root terms cancel. Apply (12) along path $j$ to get
$$
 B_{b_{ir},y}(p_j)
       =B_{b_{ir},y}(x)+\sum_s C_y(b_{ir},b_{js})a_{js}.
$$
The test uses one letter on a different path, the fresh index $y$, the letter of the step, and the row before that step. They have diffuse joint law. We do not condition on activation when bounding either error. After summing, the new root terms occur twice and the cross terms cancel by symmetry of $C_y$. This proves the claimed positive product. If all three actual angles at $y$ are good, the product is $-1$ instead.

Suppose (13) fails with positive mass along a subsequence and $\lambda=\lambda_n\to0$. Restrict each path to endpoints with $\pi_x(p)\le\lambda_n/(n\Delta_Y)$ without renormalizing. Each restricted endpoint marginal is bounded by the uniform law, because the unrestricted one is uniform. For one restricted path the mass of activity at $y$ is bounded below by the cut estimate on $F$ tested against $J$, since the restriction is independent of $y$. For all three the active restricted mass is at least the cube of that lower bound by conditional independence given $x,y$ and Jensen. Yet for any two prescribed endpoint values $p,q$ the restricted pair mass is at most
$$
             \frac{\lambda_n}{n\Delta_Y}\mathbb E_x\pi_x(q)
                       =\frac{\lambda_n}{n^2\Delta_Y}.
$$
By independence of $y$ the mass of a failed angle in any pair is at most $(n/|J|)\lambda_n$. Repetitions are included in $\Delta_Y$. This contradicts the product test, proving (13). The same proof allows either $S_b$ or $S_b^{-1}$ at each step: substitute $S_b^{-1}x$ for $x$ in (9) and (12) and use $U_b(S_b^{-1}x)=U_b(x)$.

The concentration concerns every **fixed** length. No common invariant partition or uniform control for lengths growing with $n$ has been deduced.

## 6. Near duplicates on the same indices and stronger length-three criteria

For some $\delta>0$ and some sequence $\epsilon_n\downarrow0$, at least $\delta n$ indices $b\in J$ have **both** properties
$$
 \begin{split}
 \#\{d\in J:d(f_b,f_d)\le\epsilon_n\}&\ge\delta/\Delta_Y,\\
 \#\{d\in J:d(h(b,\cdot),h(d,\cdot))\le\epsilon_n\}&\ge\delta/\Delta_Y .
 \end{split}                                                       \tag{14}
$$
In this display the letter $d$ in set notation is an index, and the two-argument $d(\cdot,\cdot)$ is Hamming distance. The partners in the two lines need not be the same.

For $c$ uniform in $Z$ and $b$ uniform in $J$, on $c\notin B_b$ the product $g_cg_{R_b c}$ is within $\epsilon_n/2$ of $f_b$ apart from negligible mass by (9), taking the tolerance to decrease sufficiently slowly. Restrict to those pairs satisfying this estimate. For each fixed $c,z$ with $R_b c=z$, all the retained indices give pairwise close $f$ columns by the triangle inequality. If a positive fraction of $b$ had $o(1/\Delta_Y)$ close partners uniformly, restricting to those $b$ would therefore give a sublaw of positive mass with atoms $o(1/(n\Delta_Y))$ per endpoint conditional on $c$, since $|J|$ is linear and degrees concentrate. This contradicts (13) for $R$ at $k=1$. To justify the restriction, if the full conditional probability is above $\lambda/(n\Delta_Y)$ there are at most $n\Delta_Y/\lambda$ such endpoints per root; the restricted mass there tends to zero at fixed $\lambda$. Use (13) on the other endpoints, then decrease $\lambda$. This proves that the fraction of $b$ failing the first bound of (14) has vanishing iterated upper limit as $\delta\downarrow0$, by diagonal selection. Use $S$ and rows of $g$ for the second bound. Intersect the two good sets. The proof also gives the bounds on any fixed positive-density subset of $J$ with constants allowed to depend on its density: run the proof of (13) with letters restricted to the subset, keeping $y$ uniform in $J$.

Consequences under the original one-colour half hypotheses:

* In [concentrated pairs §§1–4](concentrated-pairs.md), the sole rate condition $L(\Delta_Y+D(g))=o(1)$ together with its partner hypothesis on $f$ suffices for $\liminf K_3^Y>0$. Indeed under vanishing $K_3^Y$ these give (1) by the multiplicity proof there, and (2) by the argument at the start of this note. Choose a fixed small deletion under the partner hypothesis at threshold $1/2$, retaining a positive-density subset of $J$. On this subset (14) contradicts $L\Delta_Y=o(1)$. In particular the sufficient condition (5) there improves to $nD(f)(\Delta_Y+D(g))=o(1)$.
* In [two preimages §§1–3](two-preimages.md), keep (1) there and $L D(g)=o(1)$. These give (1)–(2) here by the multiplicity lower tail of that note. Apply (14) on a subset of $J$ of positive density retained in its near-duplicate hypothesis. Since $\epsilon_n$ falls below any fixed positive radius, $K\Delta_Y=o(1)$ gives a contradiction. Thus the extra condition $K D(h)=o(1)$ can be dropped.

Both improvements have duals. They do not prove (1)–(2) here unconditionally or exclude near-duplicate sets at larger scales.

## 7. A version for bounded binary rank

In the setting of §4, allow an arbitrary law on letters $i$ independent of $y$ and root. For each letter choose a permutation $T_i$ of $X$. Assume there are bit matrices $E_i(x,c)$ of uniformly bounded rank over $\mathbb F_2$ with
$$
             D(T_i x,c)+D(x,c)=E_i(x,c)                            \tag{15}
$$
apart from $o(1)$ mass in the independent law of $i,x,c$. Then (13) holds for each fixed word length in these permutations with independent letters. The statement only needs the original angle conditions, cut discrepancy, a linear set of signed skew completions as in (8) extending the actual matchings, and (15).

To see this put $K_{i,y}(x,p)=E_i(x,P_y p)$. The proof of (11) gives the two difference formulas for $W_y$, with the second using $K_{i,y}(p,x)$. Expanding in two orders gives
$$
 K_{i,y}(x,T_j p)+K_{i,y}(x,p)=K_{j,y}(p,T_i x)+K_{j,y}(p,x)       \tag{16}
$$
apart from $o(1)$ mass on independent $i,j,y,x,p$. The same error conclusion holds if, given $i,j,y$, the two rows have **any coupling of uniform marginals**. Indeed the matrix of failures, formed by adding the two sides over $\mathbb F_2$, has rank at most $4r$ where $r$ bounds the ranks in (15). It has at most $2^{4r}$ row types. For a type with proportion $a$ of rows and proportion $b$ of failing columns, a coupled test costs at most $\min(a,b)\le\sqrt{ab}$. Summing and taking Cauchy–Schwarz bounds the coupled cost by $2^{2r}$ times the square root of the independent cost. Average in the letters and $y$.

Now run the three paths of §5. For a pair of different paths, the rows just before any pair of steps have uniform individual laws given all letters, since the root is uniform. Expand $W_y(p_i,p_j)$ along path $i$ using (15) at the actual column $P_y p_j$ on activity, just as in §5. In the six-term sum the root terms cancel. Each step on path $i$ contributes the value of its $K$ at its pre-step row and at both other endpoints. Expand each second coordinate along the corresponding other path. The two values at the root cancel. Each remaining difference is paired with its transpose on the two paths by (16) and the coupling bound. This proves positive product. The rest of the proof of (13) is unchanged. No rate on the error in (15) is necessary for fixed rank.

For instance the law can include conjugates $P_d^{-1} R_b P_d$ with independent uniform $b,d\in J$. In bits their row difference in $D$ is
$$
        V_b(P_d x)U_b(P_d^{-1}c)+ V_d(R_b P_d x)+V_d(P_d x),
$$
up to negligible mass. Apply (8) at $d$ with $P_d^{-1}c$ and the input row, before and after the move. The transposed $D$ terms differ by (9) in the column coordinate. The two input pairs of the skew tests are uniform at fixed indices, and the same is true of the tested pair for (9). This gives rank at most two, and (10) even reduces the displayed expression to rank at most one up to negligible mass. Fixed products of such letters also satisfy (15) at bounded rank by telescoping, permuting the row argument of each summand, provided the individual tests retain their marginal laws.

