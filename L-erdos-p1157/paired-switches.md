# Two row permutations at one actual matching

[PROOF, provisional hand draft for audit] This addresses the transformations in [synchronization](ramsey/synchronization.md) of the parallel Ramsey thread. We get a contradiction in the **configuration-free** case, in fact for $o(n^2)$ configurations. The quadratic scale in the assumption matters in §3. Earlier half-density results usually allow $o(n^3)$ configurations.

## 1. Statement

Use the half regime and the notation of the cited note. Work in bits, with addition modulo two, and write
$$
       U_b(x)=1-F(x,b),\quad V_b(t)=1-H(b,t),\quad D(x,t)=1-G(x,t).
$$
Suppose $J\subseteq Y$ has size at least $\alpha n$ for fixed $\alpha>0$. For $b\in J$ suppose we have a permutation $\Phi_b:X\to Z$ extending the actual matching at $b$ with
$$
 K_b(x,p)=D(x,\Phi_b p)+U_b(p),\qquad
                  K_b(x,p)+K_b(p,x)=1.                            \tag{1}
$$
For $d\in J$ suppose we have a permutation $S_d:X\to X$ preserving $U_d$ and satisfying
$$
     D(S_d x,t)=D(x,t)+U_d(x)V_d(t),\qquad
     U_b(S_d x)=U_b(x)+\kappa_{bd}U_d(x)                           \tag{2}
$$
for bits $\kappa_{bd}$ on $J^2$. The skew and both equations in (2) allow $o(n^3)$ exceptions each, counting the three free indices. Permutations, preservation of $U_d$ and extension on actual edges are exact.

**Claim.** There must be $\Omega(n^2)$ actual four-edge sets on at most seven points. In particular with $o(n^2)$ such sets the two assumptions (1) and (2) of [synchronization](ramsey/synchronization.md) cannot hold together with $K_3^Y=o(1)$. Indeed take $\Phi_b=\Phi_{b,0}$ and the $S_d$ from that note, using its (8)–(10). No assumption is made on how often either value of $\kappa$ occurs. The argument below proves the claim without any reversal hypothesis given the permutations.

All estimates below apply to independent uniform choices from $J$ and the named vertex parts, with restrictions imposed without renormalization. We argue by contradiction on a subsequence with $o(n^2)$ actual configurations.

## 2. A symmetric array at each matching

Write $W_d(x)=V_d(\Phi_b x)$, suppressing the fixed $b$. There are symmetric bits $\theta^b_{de}$ such that
$$
               W_d(S_e x)=W_d(x)+\theta^b_{de}U_e(x)             \tag{3}
$$
apart from $o(n^4)$ choices of $b,d,e,x$. We require and obtain this also for the diagonal $e=d$ with $o(n^3)$ exceptions.

Indeed from (1)–(2) we have
$$
     K_b(S_d x,p)=K_b(x,p)+U_d(x)W_d(p),\qquad
     K_b(x,S_e p)=K_b(x,p)+U_e(p)W_e(x).
$$
The second formula uses skew twice. Compute $K_b(S_d x,S_e p)$ in either order. The result is
$$
       U_d(x)\big(W_d(S_e p)+W_d(p)\big)
         =U_e(p)\big(W_e(S_d x)+W_e(x)\big).
$$
These calculations are valid on independent $x,p$ since each substitution is a permutation for given indices. Errors in the first equation of (2) use the bijection $p\mapsto\Phi_b p$. Exactly the same calculation with $d=e$ is valid with the lower number of free choices. For typical $d,e$ the two hole sets have size $n/2+o(n)$. On their product the two differences are equal for almost all independent choices, hence both equal a common majority bit. Off the hole set of the input each difference is zero up to the same mean error by taking the other input in its hole set. This gives (3), with a symmetric choice of the bit.

## 3. Testing two actual positions

For each $b$ partition $J$ into at most four classes according to
$$
                   (\kappa_{bd},\theta^b_{dd})=(k,l).
$$
Take $d,e$ in the same class and require
$$
                    U_b(x)=k,\qquad U_d(x)=U_e(x)=1.             \tag{4}
$$
Set $y_d=S_d x,\ y_e=S_e x$. By (2) they are both active at $b$ up to $o(n^4)$ errors. Their actual symbols are $z_d=\Phi_b y_d,\ z_e=\Phi_b y_e$. Then
$$
 \begin{split}
 D(y_d,z_e)&=W_e(S_e x)+W_d(S_e x)
           =W_d(x)+W_e(x)+l+\theta^b_{de},\\
 D(y_e,z_d)&=W_d(S_d x)+W_e(S_d x)
           =W_d(x)+W_e(x)+l+\theta^b_{ed}.                         \tag{5}
 \end{split}
$$
For the first line use $D(y_e,z_e)=0$ followed by (2) to evaluate $D(x,z_e)$, then (2) at $d$ and (3). For $D(x,z_e)$ the tuple $e,x,z_e$ is diffuse because given $e,x$ the symbol determines $b$ at the actual row $S_e x$. For $d,x,z_e$, first fix also $e$ and use the same injection in $b$. Thus both evaluations cost $o(n^4)$ failures even on the displayed dependent inputs. The diagonal part of (3) is used with one additional free index. The reverse order is identical.

Coincidence $y_d=y_e$ costs $o(n^4)$. On (4), the first rule of (2) with a fresh symbol implies that coincidence would give $V_d\simeq V_e$ in mean on this event. But $d,e$ have diffuse pair law, so their two sign rows have inner product tending to zero in mean absolute value by the cut bound on $H$. Here $\simeq$ means vanishing normalized Hamming distance.

By symmetry the two bits in (5) agree. If they are zero and the rows differ, the two real edges at $b$ have both crosses occupied. The number of such ordered angles is $o(n^2)$ by bounded multiplicity per configuration. An ordered angle $b,y_d,y_e$ lifts to at most $n^2$ tests by choosing $d,e$, since then $x=S_d^{-1}y_d$. This proves that outside $o(n^4)$ exceptions in (4),
$$
                      W_d(x)+W_e(x)=1+l+\theta^b_{de}.           \tag{6}
$$
This is where a subcubic error alone would be insufficient.

## 4. Extending a relation from common holes

Put $R=\{x:U_b(x)=k\}$ and $R_e=R\cap\{U_e=1\}$. Define $P_d(x)=U_d(x)+W_d(x)$. For the given class we first show that for almost all $d,e$ in it,
$$
                     P_d(x)=W_e(x)+l+\theta^b_{de}
                          \quad(x\in R_e)                         \tag{7}
$$
up to a total of $o(n^4)$ failures over $b,d,e,x$. Equation (6) gives this on the half with $U_d(x)=1$. For fixed $b,e$, the counts of $U_d=1$ on $R_e$ equal $|R_e|/2+o(n)$ in mean over $d$, by cut discrepancy for $F$. Likewise $W_d+W_e=1+l+\theta^b_{de}$ has size $|R_e|/2+o(n)$ there in mean over $d$. For the latter test use cut discrepancy of $H$ after relabelling by the fixed $\Phi_b$ and weighting by the fixed sign $(-1)^{W_e(x)}$ on $R_e$. Either right-hand bit has this balance, so the possible dependence of $\theta$ on $d$ costs nothing. The two sets nearly coincide by (6), proving (7).

We claim in each class that for two indices $d,d'$ the bit $P_d+P_{d'}$ is nearly constant on the active set $A_b=\{U_b=0\}$. More precisely
$$
 \sum_{b}\ \sum_{\text{classes }C\text{ at }b}\ 
 \sum_{d,d'\in C}\ \min_{\zeta\in\{0,1\}}
          \#\{x\in A_b:P_d(x)+P_{d'}(x)\ne\zeta\}=o(n^4).         \tag{8}
$$
For $d,d',e\in C$ subtract (7) for $d,d'$. This gives constancy on $R_e$ with total error $o(n^5)$ over $b,d,d',e,x$. If $k=0$ this is $A_b\cap\{U_e=1\}$. For $k=1$ transfer by $S_e$ to the same set. Indeed by (2) and exact preservation of $U_e$ this permutation takes $R_e$ to $A_b\cap\{U_e=1\}$ up to $o(n)$ error in mean over $b,e$ with $k=1$. On $R_e$ it changes $P_d$ by $\kappa_{de}+\theta^b_{de}$ apart from negligible errors, and likewise for $d'$. Thus the difference is again constant there up to the stated total errors.

For fixed $b,d,d'$ each of the two bit classes of $P_d+P_{d'}$ inside $A_b$ meets $\{U_e=1\}$ in half its size up to $o(n)$ in mean over $e$ by the cut discrepancy of $F$. Hence the sum in (8) with an additional factor $|C|$ is $o(n^5)$. For fixed $\epsilon>0$ discard classes of size less than $\epsilon n$, at cost $O(\epsilon n^4)$ in (8). Divide by $\epsilon n$ on the others, then let $\epsilon$ decrease to zero. This proves (8).

## 5. Contradiction on a dense set of actual edges

At each $b$ and in each nonempty class take a reference index $d'$ minimizing the sum of errors in (8) over $d$. On classes of size at least $\epsilon n$ the total cost of these choices is $o(n^3)$ for fixed $\epsilon$, and smaller classes cost $O(\epsilon n^3)$ since there are at most four per $b$. It follows that on all but $o(n^2)$ actual edges $(x,b,t)$ at $b\in J$ the vector
$$
      \big(f(x,d)h(d,t)\big)_{d\in J}
            =\big((-1)^{P_d(x)}\big)_{d\in J}
$$
is within $o(n)$ entries of one of at most sixteen fixed vectors per $b$. Indeed the sign relative to the reference can vary with $x$ once for each class. Retain the largest of the sixteen groups at each $b$. This keeps $\Omega(n^2)$ real edges with one common profile per label to vanishing error on $J$.

The proof of [product columns §1](product-columns.md) applies using the profiles only on $J$. Every test label there is the label of another retained edge and thus belongs to $J$. In detail, choose an incident row whose labels retain a dense subfamily and on which the common profiles are skew on almost all label pairs. This is possible by summing squared label degrees, as in the cited proof. The six edges of a typical six-cycle in the retained $XZ$ graph then give fifteen negative pair comparisons, while the product of those comparisons equals one by cancellation at each endpoint. This contradiction proves the claim.

The conclusion leaves two cases for a configuration-free system with $K_3^Y=o(1)$. Active agreement can fail, or the two alternatives for the resampled column products in the synchronization note can fail. The switch argument only needs the displayed permutations as input.


## 6. A stronger count

Put
$$
     D_h=n^{-2}\sum_{d,e}\langle h(d,\cdot),h(e,\cdot)\rangle^2
$$
with normalized inner products. Under (1)–(2) and the original cut and angle assumptions, the actual number $N$ of configurations satisfies
$$
                         N=\Omega(n^2/D_h).                       \tag{9}
$$
In particular $N/n^2\to\infty$ since the cut bound gives $D_h=o(1)$. More generally suppose for every $\delta>0$ one may discard at most $\delta n$ indices, and at some fixed radius $r_\delta>0$ every remaining row of $h$ has at most $O_\delta(K)$ remaining neighbours within that distance. Then $N=\Omega(n^3/K)$. The same two bounds use the columns of $f$ instead when the dual permutations are available, as in the synchronization application.

To prove the general assertion choose $\delta<\alpha/2$ and restrict $J$ to the retained indices. All hypotheses are inherited, still with a linear size. In §3 ignore choices $x,d$ for which $U_d(x)=1$ but
$$
                d_{\rm Ham}(g^x g^{S_d x},h(d,\cdot))>r_\delta/3.
$$
This ignores $o(n^2)$ choices by the first rule of (2). Given $x,y$ with $y=S_d x$ and $U_d(x)=1$, the remaining possible $d$ number at most $O_\delta(K)$ by the triangle inequality. Thus for a prescribed ordered actual angle $b,y_d,y_e$ one has at most $n$ choices of $d$, then $x$ is determined, then there are only $O_\delta(K)$ choices of $e$. If $N=o(n^3/K)$ this still gives $o(n^4)$ errors in §3, a contradiction. This proves the claimed lower bound by subsequences. For (9) take $K=nD_h$ by counting pairs at distance at most $1/4$ and discarding the high-degree indices.

To apply the same proof on the other side, replace $\Phi_b$ by its inverse. Substitute the two inverse images in (1), using $U_b(\Phi_b^{-1}t)=V_b(t)$, to obtain the dual skew. The other permutation is $R_d$ of [synchronization (9)–(10)](ramsey/synchronization.md), with the transposed array of bits. This proves both estimates. The fresh-matching comparison of §2 here and the distinct-letter version in §4 of the parallel note are independent derivations of the same identity. Our use on the diagonal keeps the permutation applied to **one** uniform coordinate in each argument of the skew comparison. The two coordinates $x,p$ remain independent conditional on $b,d$ even for $e=d$.

The count uses actual reciprocal crosses. In particular it would be incorrect to substitute a count of arbitrary angles with equal cross marks for the assumption $N=o(n^3/K)$ at this step. Both missing and both occupied are possible failures of the typical angle rule, but only the latter force a configuration.

