# Comparing two transported sign families on common labels

[PROOF, provisional] In the half regime with $N=O(n^2)$, there is a sufficient condition for the **individual pair lower tail** which only uses the host. It imposes no covering condition on a putative graph of bad pairs. We use the notation of [power mask removal](power-mask-removal.md) and [compact pairs](ramsey/compact-pairs.md). All denominators are full. All assertions concern sequences, including subsequences.

## 1. Statement

For $K\subseteq Y$, $U\subseteq X$, $V\subseteq Z$ put
$$
 d_K(U,V)=n^{-2}\sum_{(p,k,z)\in E}1_K(k)|1_U(p)-1_V(z)|.
$$
Suppose that for every $\delta,\gamma>0$ there are $\tau>0$ and $q<\infty$ such that, for all large orders, the family
$$
 \{U:\exists V,K,\quad |K|\ge\delta n,\quad d_K(U,V)\le\tau\}
 \tag{1}
$$
is covered by $q$ balls of radius $\gamma$ in normalized symmetric difference. The centres can depend on the host. Then, for every $\lambda_n\to0$,
$$
 |\{(i,j):K_3(i,j)\le\lambda_n\}|=o(n^2),\qquad
 K_3(i,j)=\mathbb E_{p,z} F(p,i)F(p,j)H(i,z)H(j,z)
 G(T_i z,P_j p)G(T_j z,P_i p).                                   \tag{2}
$$
The condition with $V$ in place of $U$ also suffices by transposition. In particular it suffices if for every fixed $\delta,\gamma>0$ all sets $U$ of density in $[\gamma,1-\gamma]$ have $d_K(U,V)$ bounded below uniformly in $V$ and $|K|\ge\delta n$. No such expansion is assumed in the underlying half-regime results.

## 2. Operators and records

Otherwise prune the symmetric graph in (2) to a positive-density graph $D$ of minimum nonzero degree $\Omega(n)$. We have $\mathbb E1_D K_3=o(1)$. For each nonisolated label use the two maps $\Phi_i,\Psi_i$ extending $P_i,T_i$ from [power mask removal §§4–5](power-mask-removal.md). Put $X_p=g(p,\cdot)$, $Z_z=g(\cdot,z)$ and
$$
 (V_i u)(p)=-f(p,i)u(\Phi_i p),\qquad (W_i v)(z)=-h(i,z)v(\Psi_i z).
$$
We use the following inputs from (10)–(11) there,
$$
 V_i X_p\simeq f(p,i)Z_{\Phi_i p},\quad W_i Z_z\simeq h(i,z)X_{\Psi_i z},
 \qquad
 W_i V_k X_p\simeq-W_k V_i X_p,\quad V_i W_k Z_z\simeq-V_k W_i Z_z.   \tag{3}
$$
The swaps require $ik\in D$. Here $\simeq$ means vanishing mean normalized $L^1$ error, including the free indices. A bounded error stays negligible after a fixed prefix of independent substitutions by uniform integrability of their image laws with the labels retained. The same applies to the free index of an input vector. Every application below first drops restrictions to a dominated product law on those variables. We will not require the completed maps to be permutations or isometries.

Use the unsigned case of [compact pairs §2](ramsey/compact-pairs.md) through its (4), before any neighbourhood covering. There are $\Omega(n^4)$ records
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad
 (a,l,u),(p,j,u),(p,l,v),\qquad (p,i,w)\in E,\qquad ij,lj\in D.
 \tag{4}
$$
Indeed the two representations at $(a,j,v)$ use its own list of multiplicity at least $\alpha n$ on a positive part of the second moment. At fixed such tip the two lists of $i$ and $p$ are injective, so the $F$ cut supplies the last activation. Remove the $o(n^4)$ exceptions to $g(p,v)=-g(x,w)$ by the flip at $i$ with $j$ free.

Fix $t,u$. At an eligible $i$ write $a=T_i t$ and $l=M_u a$, a partial injection in $i$. Use only nonisolated $i,l$. Define
$$
 x_k=T_k t,\quad p_k=T_k u,\qquad
 J_i=\{k:t,u\in B_k,\ ik,lk\in D\}.
$$
Each record has $j\in J_i$. Each of $(i,j),(i,v),(i,w),(j,v),(j,w)$ determines the record. For example $j,v$ recover $x,i$ and $i,v$ recover $x,j$. In particular a parameter indexed by $t,u,i,v$ can be tested on records without a density loss in full denominators.

## 3. The two transports

For a fixed $t,u,i$ set
$$
 A_i^*= W_l V_i,\qquad B_i^*=V_l W_i,\qquad C_i=V_i W_l .
$$
The stars here only name the two operators in the direction $t$ to $u$. For $k\in J_i$ we have
$$
 A_i^* X_{x_k}\simeq W_l V_i W_k Z_t
 \simeq - W_l V_k W_i Z_t\simeq - W_l V_k X_a
 \simeq W_k V_l X_a\simeq W_k Z_u\simeq X_{p_k}.                    \tag{5}
$$
The full law of $t,u,i,k$ on this domain is dominated in $(a,i,l,k)$ by product measure. For the first swap one may use $(t,i,l,k)$ instead since $a=T_i t$ and $u=P_l a$. Likewise $u,l,i,k$ have bounded loads. All single-edge substitutions in (5) are at actual edges, with their fresh prefix labels available by these changes of variables.

For free $x,v$ there is also the evaluation rule
$$
                   (A_i^* X_x)(v)\simeq(C_i Z_v)(x).              \tag{6}
$$
Indeed the RHS is $f(x,i)h(l,\Phi_i x)g(\Psi_l\Phi_i x,v)$ by direct substitution, and the LHS gives the same expression by two single transports in (3). For $x=x_k$ use $(i,l,k,x_k)$, which determine $t,a,u$. This works on every $k$ for which $x_k$ exists, without either swap. On actual records
$$
                            C_i Z_v\simeq Z_w                     \tag{7}
$$
since $W_l Z_v\simeq X_p$ and $V_i X_p\simeq Z_w$. Here $(i,l,p,j)$ determine the record, so $i,l,p$ have bounded density, as do $i,l,v$ by $p=T_l v$. The error in (7) can be tested at $x_k$ with a fresh $k$ by injectivity. Combining (5)–(7) with the key $i,v$ gives
$$
      \sum_{\text{records}}|\{k\in J_i:g(x_k,w)\ne g(p_k,v)\}|=o(n^5).
 \tag{8}
$$
This recovers [local completion (12)](ramsey/local-completion.md). The error at the diagonal $k=j$ itself is forced in (4).

## 4. Distances agree along actual edges

Take a second eligible $i_0$ at the same $t,u$, with its own $l_0$, and write $K=J_i\cap J_{i_0}$. Put
$$
 A(p)=\|A_i^* X_p-A_{i_0}^* X_p\|_1,\qquad
 B(z)=\|B_i^* Z_z-B_{i_0}^* Z_z\|_1 .
$$
Then in full mean over $t,u,i,i_0$,
$$
 n^{-2}\sum_{(p,k,z)\in E,\ k\in K}|A(p)-B(z)|=o(1),\qquad
 n^{-1}\sum_{k\in K}A(x_k)=o(1).                                 \tag{9}
$$
The second claim follows from (5). For the first take any actual $(p,k,z)$ with $k\in K$. On average
$$
 B_i^* Z_z\simeq V_l W_i V_k X_p
 \simeq -V_l W_k V_i X_p\simeq V_k W_l V_i X_p=V_k A_i^* X_p.
 \tag{10}
$$
For the last swap replace $V_i X_p$ by $f(p,i) Z_{\Phi_i p}$ before swapping and restore it afterwards. The variables $(i,l,k,p)$ have bounded joint density after the free $a,i_0$ are integrated out. The same proof applies to $i_0$.

Compare the two instances of (10) on evaluation rows $r\in A_k$. On these rows the substitution in $V_k$ is the actual bijection onto $B_k$. Thus, writing $b_z(r),a_p(s)$ for the pointwise absolute differences defining $B(z),A(p)$,
$$
     \mathbb E_r F(r,k)b_z(r)\simeq\mathbb E_s H(k,s)a_p(s).      \tag{11}
$$
At fixed $t,u,i,i_0,z$ sum the absolute errors of replacing $F$ by $1/2$ over $k$. The additional restrictions on $k$ can be dropped, since $p=T_k z$ is unique and $b_z$ is independent of $k$. The resulting bound is $o(1)$ uniformly by the cut of $F$ and $0\le b_z\le2$. On the right fix $p$ instead and use the cut of $H$. This proves (9). Using a completed operator as an isometry on all coordinates would not justify (11).

For every fixed $\eta>0$ the two threshold sets $U_i=\{A\le d\},V_i'=\{B\le d\}$ at a common $d\in[\eta/2,\eta]$ can therefore be chosen so that
$$
   d_K(U_i,V_i')+ n^{-1}|\{k\in K:x_k\notin U_i\}|=o(1)          \tag{12}
$$
in the same mean. Average the first term over $d$, paying at most $2/\eta$ times the first error in (9). The second term is bounded by the same multiple of the second error in (9).

## 5. Selecting a common strip

Adjoin a reference $i_0$ to each record with $j\in J_{i_0}$. This gives $\Omega(n^5)$ tuples by Cauchy on the number of records at each $(t,u,j)$, since each corresponding $i$ is an admissible reference. Choose a small fixed $\delta>0$. Discard tuples having $|K|<\delta n$ and fibres $(t,u,i,i_0)$ having fewer than $\delta n$ surviving records. The total loss is at most $2\delta n^5$ since $j\in K$ and $i,j$ is a key. Take
$$
          \theta=\delta^2/10000,\qquad
          \gamma=\delta\theta/100,\qquad \eta=\gamma.
$$
Fix $t,u,i_0$ with $\Omega(n^2)$ records and vanishing normalized errors in (5) for $i_0$, (6) for the varying $i$, (7), (8) and (12). This is possible by bounded mass and the full-mean estimates. Drop $o(n)$ indices $i$ so that the errors averaged over each remaining $i$'s free indices are uniformly $o(1)$, and drop records violating (8) with a slowly vanishing tolerance on the fraction of $k$. Use a tolerance slow enough that each surviving $i$ still has at least $\delta n/2$ records, after dropping another $o(n)$ indices.

By (1) and (12), assign each such $i$ an approximant $U$ within $\gamma n$ points of $U_i$. For each of these finitely many $U$ form
$$
                C_U=\{k\in J_{i_0}: x_k\in U\}.
$$
Each used strip has size at least $(\delta-\gamma-o(1))n\ge\delta n/2$ by $K\subseteq J_{i_0}$ and injectivity of $k\mapsto x_k$. On the strip assigned to $i$, we have
$$
 n^{-1}\sum_{k\in C_U} A(x_k)\le\eta+2\gamma .
$$
Here $k$ need **not** belong to $J_i$. Average over $v$ and use (6) for $i$, the definition of $A$ and (5) for $i_0$, followed by (7) on records. Since $v$ occurs at most once for this $i$, this gives
$$
 n^{-2}\sum_{\text{records at }i}\ \sum_{k\in C_U}
          |g(x_k,w)-g(p_k,v)|\le\eta+2\gamma+o(1).
$$
Hence at least half the records of each such $i$ have at most $\theta n$ discrepancies on its strip. Only now choose one approximant with $\Omega(n^2)$ such records. No small constant needed to precede an inverse covering-number loss in the last error bound.

## 6. Packing and the bad diagonal

Fix this strip and put $Y_0=\{x_k:k\in C_U\}$. For a fixed $v$ every retained $w$ agrees with the prescribed signs $g(p_k,v)$ on $Y_0$ with at most $\theta n$ exceptions. By the cut of $G$, after dropping $o(n)$ symbols $w$, their activation sets
$$
                   L_w=\{b:w\in B_b,\ T_b w\in Y_0\}
$$
have size at least $\delta n/5$. Let $e(w,w')$ count common labels where both crosses of $w,w'$ are occupied, including the diagonal. The standard angle charge gives $\sum e=O(n^2+N)=O(n^2)$, since at distinct symbols the two pivot edges and two crossed cells form four edges on at most seven vertices with bounded reconstruction count. Drop symbols with $\sum_{w'}e(w,w')>C n$ at a sufficiently large fixed $C$. Both deletions together still leave $\Omega(n^2)$ records since $i,w$ is a key.

For each $v$ greedily thin the distinct $w$ to pair costs at most $\delta^2 n/100$, losing a factor at most $1+100C/\delta^2$. Two activation sets of the thinned list intersect in at most $(\delta^2/100+4\theta)n$ labels. Indeed the two columns agree except at $2\theta n$ rows of $Y_0$, and either endpoint there has at most one label for its own symbol. On the other labels both crosses are occupied. Thus the thinned size $m>0$ satisfies
$$
              \delta^2/25\le 1/m+\delta^2/100+4\theta
$$
by Cauchy. There are only $O(n)$ pairs $e=(v,w)$.

Now take the graph on three parts $i,j,e$ with the three edges of each record. Its $\Omega(n^2)$ generating triangles are edge-disjoint by the keys of §2. In any triangle $(i,k,e)$, the edge $i,k$ forces $k\in J_i$ and $k,e$ forces $g(x_k,w)\ne g(p_k,v)$. The record for $i,e$ allows only $o(n)$ such $k$ uniformly by (8) after trimming. This contradicts graph triangle removal and proves (2).

The proof gives a necessary obstruction even without (1). In the selected fibres of §5, no fixed number of radius-$\gamma$ balls can cover a positive fraction of the $U_i$ with the recorded loads, since the argument starting at a single occupied ball already gives the contradiction. The sets are sides of approximate splits on **common** label sets $J_i\cap J_{i_0}$. The proof does not yet exclude many distinct splits of this kind.

## 7. Checks

[DATA] [Finite accounting](code/check_codex_comparison_components.py) on 48 partial Latin squares includes 185 noninjective completed row maps, 13,334 chains in (5), 78,117 in (10), 198,080 tests of the restricted norm comparison and 15,966 threshold sweeps. There were 266 records with the stipulated sign discrepancy and 465 evaluations outside the varying label set in the strip test. The tests retain all endpoint errors and do not establish an asymptotic property of the splits.
